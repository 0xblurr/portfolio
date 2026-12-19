#!/usr/bin/env bash
# Exit on error
set -o errexit

# Modify this line as needed for your package manager (pip, poetry, etc.)
pip install -r requirements.txt

# Navigate to the frontend directory and build static assets
cd /opt/render/project/src/frontend
npm install
npm run build

# Navigate back to the Django project directory
cd /opt/render/project/src

python manage.py collectstatic --no-input

# Apply any outstanding database migrations
python manage.py migrate