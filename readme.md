# Zachary Heidemann — Personal Portfolio

My personal website and technical portfolio. I use this site to showcase my professional experience, independent engineering projects, and technical writing as I continue expanding my knowledge across software engineering and related disciplines.

[Visit the website](https://zheidemann.dev)

## Overview

This repository contains the source code for my portfolio website, including the frontend and backend services that support it. The site serves as a centralized place to document my work, share technical articles, and provide insight into my interests and approach to engineering.

## Features

- Professional background, education, and résumé
- Portfolio of personal and technical projects
- Technical articles written in Markdown
- Responsive React frontend
- Django-backed content management
- Custom Django management tooling for maintaining development data and publishing content

## Technology Stack

| Layer | Technologies |
| --- | --- |
| Frontend | React, JavaScript, React Bootstrap, CSS |
| Backend | Python, Django |
| Content | Markdown |
| Version control | Git |

## Technical Interests

My work and writing cover a range of engineering topics, including:

- Software engineering and application architecture
- Systems integration and infrastructure
- Cybersecurity
- Automation and distributed systems
- Digital logic and computer architecture
- Industrial automation and control systems

## Local Development

The frontend and Django backend should be configured for local development using their respective dependency manifests and environment settings.

1. Clone the repository.
2. Install the frontend dependencies using the package manager specified by the repository.
3. Create a Python virtual environment and install the backend dependencies.
4. Configure the required local environment variables and database settings.
5. Apply Django database migrations with `python manage.py migrate`.
6. Start the Django development server and the frontend development server.

Use the repository's management commands to seed or maintain local content when needed. Always confirm the target database before running any command that creates, updates, or deletes records. Production credentials and environment files should not be committed to version control.

## Management Commands

The custom Django management command [`dbsync`](myapp/management/commands/dbsync.py) manages blog posts in production (PostgreSQL) and development (SQLite).

Run commands from the repository root. Production operations require `DB_HOST`, `DB_NAME`, `DB_USER`, and `DB_PASSWORD` in the local `.env` file; the development database is `db.sqlite3`.

### Publish a blog post

Insert a new post into PostgreSQL using a Markdown file and a title. A UUID and timestamps are generated automatically.

```bash
python manage.py dbsync --add-new --title "Article title" --file path/to/article.md
```

Use repeatable `--field COLUMN=VALUE` options to populate additional model
columns, for example:

```bash
python manage.py dbsync --add-new --title "Article title" --file path/to/article.md --field type=project --field project=portfolio --field "excerpt=Short description"
```

Values are passed as text; Django model validation does not run. UUID, title,
content, and timestamps cannot be supplied through `--field`. The same option
works with `--add-new --seed-dev`, which creates the post locally and then
seeds from production.

### Seed development from production

Copy production blog posts into the local SQLite database.

```bash
python manage.py dbsync --seed-dev
```

Seeding inserts new records and updates records with matching UUIDs, but it does not delete local-only posts. To replace all local blog posts with the production data, run these separately:

```bash
python manage.py dbsync --clear-dev
python manage.py dbsync --seed-dev
```

> `--clear-dev` permanently deletes all blog posts from the local development database.

### Update a development blog post

Update one column of a local SQLite record by UUID:

```bash
python manage.py dbsync --update-record-dev --uuid "<post-uuid>" --column title --value "Updated title"
```

The column must exist in `myapp_blogpage`. Values are written directly to SQLite
as text; Django model validation and automatic timestamp updates do not run.
Updating `uuid` requires a valid UUID. This operation does not affect production.

### Delete a blog post

Delete a specific record by UUID from the selected database.

```bash
# Development (SQLite)
python manage.py dbsync --delete-record-dev --uuid "<post-uuid>"

# Production (PostgreSQL)
python manage.py dbsync --delete-record-prod --uuid "<post-uuid>"
```

> Production deletion is immediate and has no confirmation prompt. Verify the UUID and database connection before running it.

Use one operation flag per invocation; combining flags does not run multiple operations. To review all available arguments:

```bash
python manage.py dbsync --help
```

## Development Status

This website is an ongoing personal project. I periodically update it as I develop new projects, publish articles, and gain additional professional experience.

## Author

**Zachary Heidemann**

Software engineer with a background in IT infrastructure, full-stack development, systems integration, and automation.


https://www.linkedin.com/in/zac-h-345549188/
https://zheidemann.dev/