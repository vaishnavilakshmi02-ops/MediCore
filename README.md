# MediCore - Integrated Hospital & Patient Record Management System

A starter Django web application for an internship project. It includes a dashboard, patient, doctor, department, appointment, medical-record and invoice management, plus Django administration.

## Requirements
- Windows 10/11
- Python 3.10 or newer
- VS Code (recommended)

## Run on Windows

Open PowerShell or the VS Code terminal in this folder:

```powershell
py -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
python manage.py makemigrations hospital
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ and sign in with the superuser account you created.
Django administration: http://127.0.0.1:8000/admin/

## Main modules
- Dashboard
- Patient management
- Doctor management
- Department management
- Appointment scheduling
- Electronic medical records
- Prescriptions (managed through medical-record admin inline)
- Billing and invoices

## Important notes
- This is an educational starter project, not a production-ready hospital information system.
- Use fictional data only. Do not enter real patient health information.
- The app currently uses SQLite and Django's built-in authentication. Add role-specific permissions, audit logging, stronger validation, backups, HTTPS, and privacy/security controls before any real deployment.
- Change `SECRET_KEY`, set `DEBUG = False`, and configure production `ALLOWED_HOSTS` before deployment.
