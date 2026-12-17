# Student Management System

A Django web app to manage student records with add, edit, delete and search features.

![Student list](screenshot.png)

## Features
- Add, edit and delete students
- Search students by name
- Unique roll number and email validation
- Login and logout (all pages protected)
- Bootstrap-styled interface
- Django admin panel for managing data

## Tech Stack
- Python
- Django
- SQLite
- HTML
- Bootstrap

## Setup

```bash
git clone https://github.com/pankajsirma7-del/student-management-django.git
cd student-management-django
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Future Improvements
- Pagination
- Attendance and marks tracking
- CSV export
- Deployment