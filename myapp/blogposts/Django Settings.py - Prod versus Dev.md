When I was deploying this site one of the most annoying things I had to deal with was remember to set the DEBUG key to false, moving my database config to something more dynamic instead of sqlite3, and editing static file configuration. I hate to admit it, but I deployed this project with **DEBUG** set to True a few times.

### Databases and Static Files

One of the things I found to work around this was simply using conditionals with the **DEBUG** var. For example:

```
if not DEBUG:
    STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')
    STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

    DATABASES = {
        'default': dj_database_url.config(        
                default=os.getenv('DATABASE_URL'),        
                conn_max_age=600    
                )
            }
else:
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': 'db.sqlite3',
        }}
```

If we are not in **DEBUG** mode then we set our static root to be the staticfiles directory at the root of our project. Note we don't actually need to have the directory in the root, that's just where I see it placed most often so I assumed it's convention.
The line directly after, we configure [Whitenoise](https://whitenoise.readthedocs.io/en/stable/index.html) which allows us to serve static files from Django in a production enviornment. Normally Django assumes you will pass this responsiblity off to your web server such as Nginx, AWS S3 or some other external service. In a Dev environment, **django.contrib.staticfiles** will automatically serve static files in the **static/** directory and in **STATICFILES_DIRS**. Finally, we configure our database to be more dynamic with the use of dj_database_url, which will be a postgres DB in this site's case. 

If we are in **DEBUG** mode, then we default to using the sqlite3 database which is on my local system. This also defaults to letting Django serve our static files. These variables don't need to be in the conditonal since they are the same in production and development.

```
STATIC_URL = '/static/'

STATICFILES_DIRS = [
    os.path.join(BASE_DIR, 'frontend', 'build', 'static'),
]
```

### Django Secret Key

The secret key obviously needs to be change from the one that you get when you bootstrap a project. The solution for that is simple, and stays the same in both Prod and Dev:

```
from django.core.management.utils import get_random_secret_key

SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', get_random_secret_key())
```

Since we are on the topic of security, I should mention that you be sure to set the **ALLOWED_HOSTS** list as well to prevent HTTP host header attacks.

### Final Thoughts

It is worth setting your **DEBUG** variable to a environnment variable so you don't make the same mistakes I mentioned earlier. This will make things clearer and avoid oversight.

That is all for now! :-)