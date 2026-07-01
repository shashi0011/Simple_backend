# Scalability Note

This is a small project, but here are some basic ideas on how it can be
made scalable if trafic and usage grows:

1. **Database**
   - Currently using SQLite (good for development only).
   - For production, switch to PostgreSQL or MySQL which handle more
      users and more data better.
   - Add indexes on frequently queried fields like `owner` in the Task table.

2. **Caching**
   - Use Redis to cche frequently requested data 
     so we don't hit the database every time.
   - Cache can be invalidated whenever a task is created/updated/deleted.
 
3. **Load Balancing**
    - If one server is not enough, we can run multiple instances of the
     Django app behind a load balancer (like Nginx or AWS ELB) to
     distribute traffic.

4. **Microservices **
   - Right now auth and tasks are in the same project as separate apps.
   - If the project grows a lot, auth service and task service can be
     split into separate microservices that talk to each other via APIs.

5. **Deployment**
   - Use Docker to containarize the app so it runs the same way on any
     server.
   - Use Gunicorn or uWSGI as production WSGI server instead of Django's
     built in dev server.

6. **Logging & Monitoring**
   - Add proper logging (using Python's logging module) to track errors
     and important events.
   - Use a monitoring tool to keep an eye on server health and response
     times.

