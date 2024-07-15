#!/usr/bin/env bash
# Exit on error
set -o errexit

# Modify this line as needed for your package manager (pip, poetry, etc.)
pip install -r requirements.txt

# Convert static asset files and place them in /frontend/build
python manage.py collectstatic --no-input --clear --no-post-process --ignore=*.scss --ignore=*.sass -i admin -i rest_framework -o /frontend/build

# Apply any outstanding database migrations
python manage.py migrate