import psycopg
import dotenv
import sqlite3
import uuid
from contextlib import closing
from pathlib import Path
from django.core.management.base import BaseCommand, CommandError

class Command(BaseCommand):
    help = "Sync blog posts from PostgreSQL to SQLite"
    def add_arguments(self, parser):
        parser.add_argument(
            "--file",
            type=Path,
            help="Path to the markdown file for the new blog post content"
        )
        parser.add_argument(
            "--add-new",
            action="store_true",
            help="Flag to add new blog posts"
        )
        parser.add_argument(
            "--title",
            type=str,
            help="Title of the new blog post"
        )
        parser.add_argument(
            "--seed-dev",
            action="store_true",
            help="Flag to seed the development database"
        )
        parser.add_argument(
            "--clear-dev",
            action="store_true",
            help="Flag to clear the development database"
        )
        parser.add_argument(
            "--delete-record-prod",  
            action="store_true",
            help="Flag to delete a specific blog post"
        )
        parser.add_argument(
            "--uuid",
            type=str,
            help="UUID of the blog post to update or delete"
        )
        parser.add_argument(
            "--delete-record-dev",
            action="store_true",
            help="Flag to delete a specific blog post from the development database"
        )
        parser.add_argument(
            "--update-record-dev",
            action="store_true",
            help="Update a column of a blog post in the development database"
        )
        parser.add_argument(
            "--column",
            type=str,
            help="Column to update in the development database"
        )
        parser.add_argument(
            "--value",
            type=str,
            help="New value for the selected column"
        )
        
    def handle(self, *args, **options):
        envvars = dotenv.dotenv_values("./.env")
        file_provided = options.get("file")
        title_provided = options.get("title")
        
        if options.get("update_record_dev"):
            if any(options.get(flag) for flag in (
                "clear_dev", "add_new", "seed_dev",
                "delete_record_dev", "delete_record_prod"
            )):
                raise CommandError("--update-record-dev cannot be combined with another operation.")
            if not options.get("uuid") or not options.get("column") or options.get("value") is None:
                raise CommandError("--update-record-dev requires --uuid, --column and --value.")
            try:
                record_uuid = uuid.UUID(options["uuid"]).hex
            except ValueError as e:
                raise CommandError("Invalid record UUID.") from e

            column = options["column"]
            value = options["value"]
            if column == "uuid":
                try:
                    value = uuid.UUID(value).hex
                except ValueError as e:
                    raise CommandError("Invalid new UUID.") from e
            try:
                with closing(sqlite3.connect("file:db.sqlite3?mode=rw", uri=True)) as conn:
                    with conn:
                        columns = {row[1] for row in conn.execute("PRAGMA table_info(myapp_blogpage)")}
                        if column not in columns:
                            raise CommandError(f"Unknown blog post column: {column}")
                        quoted_column = '"' + column.replace('"', '""') + '"'
                        cursor = conn.execute(
                            f"UPDATE myapp_blogpage SET {quoted_column} = ? WHERE uuid = ?",
                            (value, record_uuid)
                        )
                        if cursor.rowcount == 0:
                            raise CommandError(f"No development blog post found with UUID {options['uuid']}.")
            except sqlite3.Error as e:
                raise CommandError(f"Error updating development blog post: {e}") from e
            self.stdout.write(self.style.SUCCESS("Updated development blog post."))

        elif options.get("clear_dev"):
            try:
                with sqlite3.connect("db.sqlite3") as conn:
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM myapp_blogpage")
                    conn.commit()
                    self.stdout.write("Done", self.style.SUCCESS)
            except Exception as e:
                self.stderr.write(f"Error clearing development database: {e}")
                return
            finally:
                if conn:
                    conn.close()
                        
        elif options.get("add_new") and title_provided and file_provided and not options.get("seed_dev"):
            markdown_file = Path(file_provided).read_text(encoding="utf-8")
            try:
                conn = psycopg.connect(
                    host=envvars["DB_HOST"],
                    dbname=envvars["DB_NAME"],
                    user=envvars["DB_USER"],
                    password=envvars["DB_PASSWORD"],
                    port=5432
                )
                with conn.cursor() as cursor:
                    cursor.execute(
                        "INSERT INTO myapp_blogpage (uuid, title, content, created_at, updated_at) VALUES (gen_random_uuid(), %s, %s, NOW(), NOW())",
                        (title_provided, markdown_file)
                    )
                    conn.commit()
                    self.stdout.write("Done", self.style.SUCCESS)
            except Exception as e:
                self.stderr.write(f"Error inserting new blog post: {e}")
                return
            finally:        
                if conn:
                    conn.close()
        
        elif options.get("seed_dev"):
            if options.get("add_new") and title_provided and file_provided:
                try:
                    with sqlite3.connect("db.sqlite3") as conn:
                        cursor = conn.cursor()
                        cursor.execute(
                            "INSERT INTO myapp_blogpage (uuid, title, content, created_at, updated_at) VALUES (?, ?, ?, CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)",
                            (uuid.uuid4().hex, title_provided, Path(file_provided).read_text(encoding="utf-8"))
                        )
                        conn.commit()
                except Exception as e:
                    self.stderr.write(f"Error inserting new blog post into dev database: {e}")
                    return
            existing_rows = []
            self.stdout.write("Fetching prod rows", self.style.NOTICE)
            conn = psycopg.connect(
                host=envvars["DB_HOST"],
                dbname=envvars["DB_NAME"],
                user=envvars["DB_USER"],
                password=envvars["DB_PASSWORD"],
                port=5432
            )
            with conn.cursor() as cursor:
                sql = "SELECT uuid, title, content, created_at, updated_at FROM myapp_blogpage"
                cursor.execute(sql)
                rows = cursor.fetchall()
                existing_rows.extend(rows)
                
            try:
                with sqlite3.connect("db.sqlite3") as conn:
                    cursor = conn.cursor()
                    sql = """
                        INSERT INTO myapp_blogpage (uuid, title, content, created_at, updated_at)
                        VALUES (?, ?, ?, ?, ?)
                        ON CONFLICT(uuid) DO UPDATE SET
                            title = excluded.title,
                            content = excluded.content,
                            created_at = excluded.created_at,
                            updated_at = excluded.updated_at
                    """
                    for row in existing_rows:
                        cursor.execute(sql, (str(row[0]).replace("-", ""), *row[1:]))
                    conn.commit()
                    self.stdout.write("Seeded :o", self.style.SUCCESS)
            except Exception as e:
                self.stderr.write(f"Error seeding development database: {e}")
                return
            finally:
                if conn:
                    conn.close()
                    
        elif options.get("delete_record_dev") and options.get("uuid"):
            try:
                with sqlite3.connect("db.sqlite3") as conn:
                    cursor = conn.cursor()
                    cursor.execute(
                        "DELETE FROM myapp_blogpage WHERE uuid = ?",
                        (options.get("uuid").replace("-", ""),)
                    )
                    conn.commit()
                    self.stdout.write("Deleted", self.style.SUCCESS)
            except Exception as e:
                self.stderr.write(f"Error deleting blog post from development database: {e}")
                return
        
        elif options.get("delete_record_prod") and options.get("uuid"):
            try:
                conn = psycopg.connect(
                    host=envvars["DB_HOST"],
                    dbname=envvars["DB_NAME"],
                    user=envvars["DB_USER"],
                    password=envvars["DB_PASSWORD"],
                    port=5432
                )
                with conn.cursor() as cursor:
                    cursor.execute(
                        "DELETE FROM myapp_blogpage WHERE uuid = %s",
                        (options.get("uuid"),)
                    )
                    conn.commit()
                    self.stdout.write("Deleted", self.style.SUCCESS)
            except Exception as e:
                self.stderr.write(f"Error deleting blog post from production database: {e}")
                return
            finally:
                if conn:
                    conn.close()
                
        else:
            self.stderr.write("Nothing was done", self.style.NOTICE)