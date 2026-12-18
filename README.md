# SWYNEX – Task 4: Test and Deploy

Django Inventory Portal prepared for the SWYNEX Technologies simulated inventory project.

## Features
- Django authentication with login and logout.
- Inventory list, search, add, edit and delete.
- Role-based permissions: Owner (full access), Agent (view/add/edit), Requester (view only).
- Django automated tests for model constraints, authentication and role permissions.
- Production-oriented settings, WhiteNoise static files, Gunicorn and Render deployment blueprint.

## Local setup (Windows PowerShell)
```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py migrate
python manage.py setup_roles
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Run validation
```powershell
python manage.py check
python manage.py test
python manage.py check --deploy
```
`check --deploy` may report warnings when using local development settings. Configure a production secret key, HTTPS, allowed hosts and secure cookies before public deployment.

## Test users
Create users through Django admin or `createsuperuser`, then assign one of the `Owner`, `Agent`, or `Requester` groups in `/admin/`. Do not use sample credentials on a public deployment.

## Deployment (Render)
1. Push this repository to GitHub.
2. In Render, create a new Blueprint and select this repository.
3. Review the service configuration and deploy.
4. Create a superuser using the Render Shell: `python manage.py createsuperuser`.
5. In Django admin, create/assign user groups using `python manage.py setup_roles` and assign users to the appropriate group.
6. Open the deployed URL and verify login, inventory list and role restrictions.

The included blueprint uses SQLite for a simple demonstration. For durable production data, attach a managed PostgreSQL database and set `DATABASE_URL`. Configure `ALLOWED_HOSTS` and HTTPS settings for the final host.

## Permission policy
- Owner: view, add, change and delete inventory records.
- Agent: view, add and change inventory records; cannot delete.
- Requester: view only.
- Anonymous visitors: redirected to the login page.

## Assumptions and limitations
- This is a simulated training project; all data should be supplied practice data or synthetic test records.
- No real customer, employee or business-sensitive data is included.
- Role names are implemented using Django Groups and model permissions.
- The deployment blueprint is a starting point. A successful live deployment requires a hosting account, configured environment variables and a deployment run; this archive does not claim that a live service has already been deployed.
- SQLite is used by default for local evaluation. Use managed PostgreSQL for persistent hosted deployment.
