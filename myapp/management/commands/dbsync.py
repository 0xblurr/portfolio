import psycopg
import dotenv
import sqlite3
import uuid
from pathlib import Path
from django.core.management.base import BaseCommand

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
            help="UUID of the blog post to delete"
        )
        parser.add_argument(
            "--delete-record-dev",
            action="store_true",
            help="Flag to delete a specific blog post from the development database"
        )
        
    def handle(self, *args, **options):
        envvars = dotenv.dotenv_values("./.env")
        file_provided = options.get("file")
        title_provided = options.get("title")
        
        if options.get("clear_dev"):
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