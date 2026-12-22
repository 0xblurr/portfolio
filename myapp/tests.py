import sqlite3
import tempfile
import uuid
from contextlib import closing
from io import StringIO
from pathlib import Path
from unittest.mock import MagicMock, patch

from django.core.management import call_command, CommandError
from django.test import SimpleTestCase


class UpdateDevRecordTests(SimpleTestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.database = Path(self.directory.name) / "db.sqlite3"
        self.record_uuid = uuid.uuid4()
        self.other_uuid = uuid.uuid4()
        self.connect = sqlite3.connect
        with closing(self.connect(self.database)) as conn:
            with conn:
                conn.execute("CREATE TABLE myapp_blogpage (uuid TEXT PRIMARY KEY, title TEXT, content TEXT)")
                conn.executemany(
                    "INSERT INTO myapp_blogpage VALUES (?, ?, ?)",
                    [(self.record_uuid.hex, "Original", "Content"), (self.other_uuid.hex, "Other", "Content")],
                )

    def update(self, *args):
        with patch("myapp.management.commands.dbsync.sqlite3.connect") as connect:
            connect.side_effect = lambda *args, **kwargs: self.connect(self.database)
            return call_command("dbsync", "--update-record-dev", *args, stdout=StringIO())

    def rows(self):
        with closing(self.connect(self.database)) as conn:
            return conn.execute("SELECT uuid, title, content FROM myapp_blogpage ORDER BY title").fetchall()

    def test_updates_only_requested_column_and_record(self):
        value = "Updated 'title'; DROP TABLE myapp_blogpage"
        self.update("--uuid", str(self.record_uuid), "--column", "title", "--value", value)
        self.assertEqual(self.rows(), [
            (self.other_uuid.hex, "Other", "Content"),
            (self.record_uuid.hex, value, "Content"),
        ])

    def test_supports_empty_values_and_normalizes_new_uuid(self):
        self.update("--uuid", self.record_uuid.hex, "--column", "title", "--value=")
        new_uuid = uuid.uuid4()
        self.update("--uuid", str(self.record_uuid), "--column", "uuid", "--value", str(new_uuid))
        self.assertIn((new_uuid.hex, "", "Content"), self.rows())

    def test_rejects_missing_arguments_invalid_columns_and_missing_records(self):
        with self.assertRaisesMessage(CommandError, "requires --uuid, --column and --value"):
            self.update("--uuid", str(self.record_uuid), "--column", "title")
        with self.assertRaisesMessage(CommandError, "Unknown blog post column"):
            self.update("--uuid", str(self.record_uuid), "--column", 'title" = 1 --', "--value", "x")
        with self.assertRaisesMessage(CommandError, "No development blog post found"):
            self.update("--uuid", str(uuid.uuid4()), "--column", "title", "--value", "x")
        self.assertIn((self.record_uuid.hex, "Original", "Content"), self.rows())

    def test_rejects_invalid_uuids_and_other_operations(self):
        with self.assertRaisesMessage(CommandError, "Invalid record UUID"):
            self.update("--uuid", "invalid", "--column", "title", "--value", "x")
        with self.assertRaisesMessage(CommandError, "Invalid new UUID"):
            self.update("--uuid", str(self.record_uuid), "--column", "uuid", "--value", "invalid")
        with self.assertRaisesMessage(CommandError, "cannot be combined"):
            self.update("--clear-dev")
        self.assertEqual(len(self.rows()), 2)


class UpdateProdRecordTests(SimpleTestCase):
    def setUp(self):
        self.record_uuid = uuid.uuid4()
        self.connection = MagicMock()
        self.connection.__enter__.return_value = self.connection
        self.cursor = self.connection.cursor.return_value.__enter__.return_value
        self.cursor.fetchall.return_value = [("uuid",), ("title",), ("content",)]
        self.cursor.rowcount = 1
        self.connect_patcher = patch(
            "myapp.management.commands.dbsync.psycopg.connect",
            return_value=self.connection,
        )
        self.connect = self.connect_patcher.start()
        self.addCleanup(self.connect_patcher.stop)

    def update(self, *args):
        return call_command("dbsync", "--update-record-prod", *args, stdout=StringIO())

    def test_updates_requested_column_and_record(self):
        value = "Updated 'title'; DROP TABLE myapp_blogpage"
        self.update("--uuid", str(self.record_uuid), "--column", "title", "--value", value)

        self.assertEqual(self.cursor.execute.call_count, 2)
        query, parameters = self.cursor.execute.call_args.args
        self.assertEqual(parameters, (value, self.record_uuid))
        self.assertEqual(
            query.as_string(),
            'UPDATE myapp_blogpage SET "title" = %s WHERE uuid = %s',
        )
        self.connect.assert_called_once()

    def test_rejects_invalid_uuid_and_unknown_columns(self):
        with self.assertRaisesMessage(CommandError, "Invalid record UUID"):
            self.update("--uuid", "invalid", "--column", "title", "--value", "x")

        with self.assertRaisesMessage(CommandError, "Unknown blog post column"):
            self.update(
                "--uuid", str(self.record_uuid), "--column", 'title" = 1 --', "--value", "x"
            )
        self.cursor.execute.assert_called_once()


class AddNewTests(SimpleTestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.file = Path(self.directory.name) / "post.md"
        self.file.write_text("Markdown content", encoding="utf-8")
        self.connection = MagicMock()
        self.connection.__enter__.return_value = self.connection
        self.cursor = self.connection.cursor.return_value.__enter__.return_value
        self.cursor.fetchall.return_value = []
        self.connect_patcher = patch(
            "myapp.management.commands.dbsync.psycopg.connect",
            return_value=self.connection,
        )
        self.connect = self.connect_patcher.start()
        self.addCleanup(self.connect_patcher.stop)
        self.env_patcher = patch(
            "myapp.management.commands.dbsync.dotenv.dotenv_values",
            return_value={"DB_HOST": "host", "DB_NAME": "db", "DB_USER": "user", "DB_PASSWORD": "password"},
        )
        self.env_patcher.start()
        self.addCleanup(self.env_patcher.stop)

    def add(self, *args):
        return call_command(
            "dbsync", "--add-new", "--title", "Title", "--file", str(self.file),
            *args, stdout=StringIO(),
        )

    def test_inserts_multiple_fields_with_parameterized_values(self):
        value = "text='; DROP TABLE myapp_blogpage; --"
        self.add("--field", "type=project", "--field", "project=", "--field", f"excerpt={value}")
        query, parameters = self.cursor.execute.call_args.args
        self.assertEqual(
            query.as_string(),
            'INSERT INTO myapp_blogpage ("uuid", "title", "content", "created_at", '
            '"updated_at", "type", "project", "excerpt") VALUES '
            '(gen_random_uuid(), %s, %s, NOW(), NOW(), %s, %s, %s)',
        )
        self.assertEqual(parameters, ("Title", "Markdown content", "project", "", value))

    def test_existing_add_new_without_extra_fields(self):
        self.add()
        query, parameters = self.cursor.execute.call_args.args
        self.assertNotIn('"type"', query.as_string())
        self.assertEqual(parameters, ("Title", "Markdown content"))

    def test_rejects_invalid_fields_before_connecting(self):
        for field in ("type", "=value", "unknown=value", "title=value", 'type"=value'):
            with self.subTest(field=field), self.assertRaises(CommandError):
                self.add("--field", field)
        with self.assertRaisesMessage(CommandError, "Duplicate blog post column"):
            self.add("--field", "type=one", "--field", "type=two")
        with self.assertRaisesMessage(CommandError, "cannot be combined"):
            self.add("--field", "type=one", "--clear-dev")
        with self.assertRaisesMessage(CommandError, "--field requires"):
            call_command("dbsync", "--field", "type=one", stdout=StringIO())
        self.connect.assert_not_called()

    def test_add_new_seed_dev_inserts_fields_into_sqlite(self):
        database = Path(self.directory.name) / "db.sqlite3"
        original_connect = sqlite3.connect
        with closing(original_connect(database)) as conn:
            conn.execute(
                """CREATE TABLE myapp_blogpage (
                    uuid TEXT PRIMARY KEY, title TEXT NOT NULL, content TEXT NOT NULL,
                    type TEXT NOT NULL, project TEXT, excerpt TEXT,
                    created_at TEXT NOT NULL, updated_at TEXT NOT NULL
                )"""
            )
        with patch("myapp.management.commands.dbsync.sqlite3.connect") as dev_connect:
            dev_connect.side_effect = lambda *args, **kwargs: original_connect(database)
            self.add("--seed-dev", "--field", "type=project", "--field", "excerpt=local")
        with closing(original_connect(database)) as conn:
            row = conn.execute(
                "SELECT uuid, title, content, type, project, excerpt FROM myapp_blogpage"
            ).fetchone()
        uuid.UUID(hex=row[0])
        self.assertEqual(row[1:], ("Title", "Markdown content", "project", None, "local"))


class SeedDevTests(SimpleTestCase):
    def test_copies_all_blog_fields_from_production(self):
        with tempfile.TemporaryDirectory() as directory:
            database = Path(directory) / "db.sqlite3"
            original_connect = sqlite3.connect
            with closing(original_connect(database)) as conn:
                conn.execute(
                    """
                    CREATE TABLE myapp_blogpage (
                        uuid TEXT PRIMARY KEY,
                        title TEXT NOT NULL,
                        content TEXT NOT NULL,
                        type TEXT NOT NULL,
                        project TEXT NOT NULL,
                        excerpt TEXT NOT NULL,
                        created_at TEXT NOT NULL,
                        updated_at TEXT NOT NULL
                    )
                    """
                )

            record_uuid = uuid.uuid4()
            production_row = (
                record_uuid, "Title", "Content", "project", "portfolio",
                "Excerpt", "2024-01-01", "2024-01-02",
            )
            production_connection = MagicMock()
            production_cursor = production_connection.cursor.return_value.__enter__.return_value
            production_cursor.fetchall.return_value = [production_row]

            with patch(
                "myapp.management.commands.dbsync.psycopg.connect",
                return_value=production_connection,
            ), patch("myapp.management.commands.dbsync.sqlite3.connect") as dev_connect:
                dev_connect.side_effect = lambda *args, **kwargs: original_connect(database)
                call_command("dbsync", "--seed-dev", stdout=StringIO())

            with closing(original_connect(database)) as conn:
                seeded_row = conn.execute(
                    """
                    SELECT uuid, title, content, type, project, excerpt, created_at, updated_at
                    FROM myapp_blogpage
                    """
                ).fetchone()

            self.assertEqual(seeded_row, (record_uuid.hex, *production_row[1:]))
