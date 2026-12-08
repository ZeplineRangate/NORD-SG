# Norvinsky Survival Guide (NORD-SG)

## Project Overview

Norvinsky Survival Guide (NORD-SG) is a Django-based web application for browsing, managing, and comparing equipment from *Escape from Tarkov*.

The application focuses on three equipment categories:

- **Weapons:** Weapon specifications such as caliber, fire rate, ergonomics, and recoil.
- **Ammunition:** Ammunition statistics including damage, penetration, armor damage, and muzzle velocity.
- **Armor:** Body armor, armored rigs, and ballistic plates, including armor class, durability, and protection areas.

The project also includes equipment searching, user authentication, favorites, and equipment management features.

## Requirements
The following instructions explain how to set up and run the project locally. In the future, this project may be deployed and hosted online, allowing users to access the application directly through a web browser.

The only software required to be installed beforehand is **Python 3**.

Django and other Python dependencies can be installed using the instructions below. A virtual environment is recommended to keep project dependencies separate from other Python installations.

No separate database server is required because the project uses SQLite.

## 1. Download and Extract the Project

Download the project ZIP file and extract it to a directory of your choice.

Open a terminal or command prompt and navigate to the extracted project directory containing `manage.py`.

For example:

```bash
cd termproject
```

All subsequent commands should be executed from the directory containing `manage.py`.

## 2. Create a Virtual Environment

A virtual environment allows the project to use its own Python packages without affecting other projects.

**Windows:**

```bash
python -m venv .venv
```

Activate the environment in Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

Or in PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Once activated, the terminal should display `(.venv)` before the command prompt.

If `pip` is unavailable, try:

```bash
python -m ensurepip --upgrade
```

## 3. Install Dependencies

With the virtual environment activated, install the required Python packages:

```bash
python -m pip install -r requirements.txt
```

This installs the dependencies listed in `requirements.txt`, including Django.

If the project does not include a `requirements.txt` file and only uses Django, install Django manually:

```bash
python -m pip install Django
```

No additional database installation is necessary.

## 4. Initialize the Database

The project uses Django's SQLite database.

Run the following command to apply database migrations:

```bash
python manage.py migrate
```

This creates the necessary database tables if they do not already exist.

If changes have been made to the models and migrations need to be generated, run:

```bash
python manage.py makemigrations
python manage.py migrate
```

If an existing `db.sqlite3` database is included with the project, Django will use it according to the database configuration in `termproject/settings.py`.

## 5. Create an Administrator Account

To access Django's administration interface and manage application data, create a superuser:

```bash
python manage.py createsuperuser
```

Follow the prompts to enter a username, email address (optional), and password.

This account can be used to access the Django admin interface and perform administrative operations.

## 6. Run the Development Server

Start the Django development server:

```bash
python manage.py runserver
```

By default, the server runs at:

**http://127.0.0.1:8000/**

Open this address in a web browser to access Norvinsky Survival Guide.

To access the Django administration interface, visit:

**http://127.0.0.1:8000/admin/**

Log in using the superuser account created in the previous step.

To stop the server, press `Ctrl + C` in the terminal.

## 7. Using the Application

After starting the server, users can:

1. Browse equipment across the Weapons, Ammunition, and Armor categories.
2. Search for equipment and view its detailed specifications.
3. Compare ammunition statistics.
4. Register an account and log in.
5. Save equipment to their favorites.
6. Access equipment management features according to their account permissions.

Administrators can also manage database records through the Django administration interface.

If the database is empty, equipment records must be added before they appear in the application.

## 8. Project Structure

The main Django project is organized as follows:

```text
termproject/
│
├── manage.py
├── requirements.txt
├── db.sqlite3
│
├── termproject/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
└── armor/
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── admin.py
    ├── migrations/
    └── templates/
        └── armor/
```

Important files:

- `manage.py`: Django command-line utility for running and managing the application.
- `termproject/settings.py`: Project configuration, installed applications, and database settings.
- `termproject/urls.py`: Main URL routing configuration.
- `armor/models.py`: Database models for equipment.
- `armor/views.py`: Application request handling and business logic.
- `armor/urls.py`: URL routes for application features.
- `armor/admin.py`: Django administration configuration.
- `armor/templates/armor/`: HTML templates used to render application pages.
- `db.sqlite3`: SQLite database file, created when migrations are applied if not already present.

## 9. Troubleshooting

### Django is not installed

If the terminal displays `ModuleNotFoundError: No module named 'django'`, ensure the virtual environment is activated and install the dependencies:

```bash
python -m pip install -r requirements.txt
```

### Database tables do not exist

If Django reports a missing database table, apply the migrations:

```bash
python manage.py migrate
```

### Port 8000 is already in use

Start the development server on another port:

```bash
python manage.py runserver 8001
```

Then open:

http://127.0.0.1:8001/

### Virtual environment is not activated

Make sure the virtual environment is activated before installing dependencies or running the application.

## 10. Shutting Down

Press `Ctrl + C` to stop the development server.

To deactivate the virtual environment, run:

```bash
deactivate
```

## Technologies Used

- Python 3
- Django
- SQLite
- HTML and CSS
- Django Template System
- Django Authentication System

## Notes

This application was developed as an academic term project and is intended to run locally using Django's development server.

The development server is not intended for production deployment.

*Escape from Tarkov* and related game content belong to their respective owners. This project is an unofficial educational application.