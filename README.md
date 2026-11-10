# Term Project

Due: Nov 30th, 11:59PM

| Grading Criteria | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Weight |
|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------|
| Functionality    | *Functionality doesn't count if the app doesn't run.*<br>20 points – core features implemented<br>10 points – app functions without errors or crashes, even with unexpected input                                                                                                                                                                                                                                                                                                                                                                                                                                          | 30     |
| Data Management  | 5 points - stores and retrieves data using a database<br>10 points - relationships between models appropriately defined<br>5 points - use of more advanced features like model methods or abstract classes                                                                                                                                                                                                                                                                                                                                                                                                                 | 20     |
| Code Quality     | 5 points - logical organization of components into apps, views, models, templates<br>5 points - code is readable with comments where appropriate and meaningful variable/function names<br>5 points - DRY principle - code should not be duplicated                                                                                                                                                                                                                                                                                                                                                                       | 15     |
| Documentation    | README contains detailed information on how to set up and run project, with the only assumption being that Python 3 is installed on the system.<br>*I strongly recommend you actually TEST your installation instructions on a lab computer that you didn't develop your project on.*                                                                                                                                                                                                                                                                                                                                     | 10     |
| Ambition         | If you build a simple web application that allows visitors to create, read, update, and delete records in a database you will receive only 5 points for this section. For each of the following features you include in your application, you will receive an additional 10 points each for this section, provided that they actually work! (Maximum 25 points for this section)<br>- Support for multimedia (images, audio, video)<br>- Client-side JavaScript and Ajax<br>- User accounts<br>- Persistence (cookies, local storage, session storage)<br>- Compression<br>- Digital watermarking | 25     |

## AI Use

You may use AI to assist with research and debugging, but you may not vibe-code your project. See course syllabus for details.

JimmyGPT may be a helpful resource, and has access to any code in your repository that is pushed to github.com. You can access JimmyGPT at [chat.carleton.university](https://chat.carleton.university).

## Submitting the Project

This repository contains a minimal Django project with no apps or models. Build off of this for your project.

The project is submitted by committing and pushing to the main branch of this repository.

## Setup to run locally

```bash
python -m venv .venv
source .venv/bin/activate          # macOS/Linux
.venv\Scripts\activate             # Windows
pip install -r requirements.txt
cp .env.example .env
```

The values in `.env.example` work as they are for local development, so no editing is needed to get started.

```bash
python manage.py migrate
python manage.py runserver
```

Then access the server at http://localhost:8000

## Configuration Notes

Usually when developing web applications, we have a development version of the application running on the developer's
computer that we can make live changes to. Then we have the live ("production") version of the application that other
users have access to.

We want to use different settings in our development server versus our production server. Typically when we've
completed a feature for our application, we would want to push the changes to our source code to the production server,
but we don't want our local development settings to be pushed to the production server.

These settings include things like:
* Is the server running in debug mode?
* What is the URL of the server (e.g. 127.0.0.1:8000 or example.com)?
* What secret keys does the server use?

We don't want to hardcode the values for these settings in the application source code that we send to github, because
we actually want these settings to be different when developing locally versus remotely.

To solve this problem, we store values for these settings in *environment variables*. Locally, we [read these variables
from a file](https://django-environ.readthedocs.io/) called `.env` that is excluded from version control with the
`.gitignore` file. The file `.env.example` has a working local value for each one.

A production server would read these variables from the server environment instead, and pick up different values.

Here are some variables that we can set in Django:

| Variable               | Description                                 | Local values                                  |
|------------------------|---------------------------------------------|-----------------------------------------------|
| `SECRET_KEY`           | used by some security features              | `django-insecure-local-development-only`      |
| `DEBUG`                | detailed error pages in HTTP responses      | `True`                                        |
| `ALLOWED_HOSTS`        | domains the server can run on               | `localhost,127.0.0.1`                         |
| `CSRF_TRUSTED_ORIGINS` | urls that forms can be submitted from       | `http://localhost:8000,http://127.0.0.1:8000` |
| `DATABASE_URL`         | location of application database            | `sqlite:///db.sqlite3`                        |
| `STATIC_ROOT`          | location of static files (e.g. css, images) | `staticfiles`                                 |
| `MEDIA_ROOT`           | location of user-uploaded files             | `media`                                       |
