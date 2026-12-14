# Tech Amplifiers | Django Module 1

Introduction to Web Development and Django. This project contains the final practical examples from Module 1. Employee information is sample data, not stored in a database yet.

## Requirements
Python 3.12, Django 5.2 LTS, PyCharm or a terminal.

## Run on Windows
Open the extracted project folder (the folder containing manage.py) in PyCharm. In Command Prompt run:

```bat
python -m venv venv
venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

For PowerShell, use `.\venv\Scripts\Activate.ps1` instead of the activation command above. If activation is blocked, use Command Prompt or the virtual environment's Python executable directly.

## Expected outputs

| URL | Output |
| --- | --- |
| http://127.0.0.1:8000/ | Welcome to Employee Management System |
| http://127.0.0.1:8000/about/ | This application is developed using Django |
| http://127.0.0.1:8000/contact/ | Contact Tech Amplifiers |
| http://127.0.0.1:8000/employee/ | JSON employee details |
| http://127.0.0.1:8000/admin/ | Django Admin |

For the first welcome-message exercise, temporarily change the home view to return `HttpResponse("Welcome to Tech Amplifiers!")`. Restore the final message afterwards.

## Admin
Stop the server with Ctrl+C, run `python manage.py createsuperuser`, enter your own credentials, then run the server again and visit /admin/.

## Checks and tests
```bash
python manage.py check
python manage.py test
```

## Notes
This is a local learning project, not production configuration. The development-only secret key is public by design. Do not use it in production. Do not upload virtual environments, databases or real credentials. The database is recreated using migrations. Dependencies use the Django 5.2 patch series so pip can install an available security patch.

Official documentation: https://docs.djangoproject.com/en/5.2/
