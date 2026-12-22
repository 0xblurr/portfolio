import sqlite3
import tempfile
import uuid
from contextlib import closing
from io import StringIO
from pathlib import Path
from unittest.mock import patch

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
