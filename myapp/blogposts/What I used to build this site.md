## What I used

This site is built with Django and React with a Postgres database for storing blog posts. I didn't feel a CMS was worth it in this case since I likely won't post on the blog on the regular. 

Whipping up a quick script to run an insert is simple: 

```
import psycopg2
from uuid import uuid4
from datetime import datetime as DateTime

try:
    # Connect to PostgreSQL database
    conn = psycopg2.connect(
        dbname="",
        user="",
        password="",
        host="",
        port=""
    )
    print("Connected!")

    # Create a cursor object
    cur = conn.cursor()

    with open('index.md', 'r', encoding='utf-8') as file:
        mkdown_content = file.read()

    uuid = str(uuid4())
    # Example SQL INSERT statement
    cur.execute("""
        INSERT INTO table_name (col1, col2, col3, col4, col5))
        VALUES (%s, %s, %s, %s, %s);
    """, ("value1", "value2", "value3", "value4", "value5"))

    # Commit the transaction
    conn.commit()
    print("Record inserted!")

except psycopg2.Error as e:
    conn.rollback()  # Rollback the transaction in case of error
    print(f"Error: Could not insert record. {e}")

finally:
    # Close cursor and connection
    if conn:
        cur.close()
        conn.close()
        print("PostgreSQL connection is closed")
```


I opted to host on [Render](https://render.com/) and am using [Whitenoise](https://whitenoise.readthedocs.io/en/stable/django.html) to serve static files. 

Routing is handled with React, using a catch all route in the Django urls.py to send that responsiblity back to the frontend. The API endpoint comes first of course, so API calls are correctly routed to their associated views. I guess I shouldn't say views in plural since I also used the Django Rest Framework and their viewsets. This greatly simplified setting up an API to serve my blog posts. 

Finally, for poking around the database tables I used [DBeaver](https://dbeaver.io/). An absolutely wonderful tool. 

That's pretty much it! It's a fairly simple setup backend wise. Most of the work was on the frontend.

Maybe at some point in the future I'll write a post on how to bootstrap a Django/React project.