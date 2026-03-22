### Name: Ron Vincent Cada
CSIPT01-M069<br>
Semi-Finals Activity


# EnrollmentProject

A Django REST Framework project for basic student enrollment management with full CRUD operations.

## Features

- Student model with field validation
- REST API for create, read, update, and delete
- Unique validation for email and student number

## Project Structure

- EnrollmentProject/: Django project settings and root URLs
- enrollment/: App containing models, serializers, views, and app routes
- manage.py: Django management entry point

## Student Fields

The API manages these student fields:

- first_name
- last_name
- email
- age
- student_number
- course
- year_level

## Requirements

Install dependencies in your virtual environment:

```bash
pip install djangorestframework
```

## Setup and Run

1. Navigate to the project folder.
2. Apply migrations.
3. Run the development server.

```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Server URL:

- http://127.0.0.1:8000/

## API Base URL

- http://127.0.0.1:8000/api/

## Endpoints

- GET /api/students/
- POST /api/students/
- GET /api/students/<id>/
- PUT /api/students/<id>/
- DELETE /api/students/<id>/

## Validation Rules

- email must be valid and unique
- student_number must be unique and follow your format (example: A23-25524)
- age must be a positive integer
- year_level must be between 1 and 5
- course cannot be empty

## Sample JSON Payload

```json
{
  "first_name": "Mike Andrei",
  "last_name": "Gomez",
  "email": "mikeandrei.gomez@example.com",
  "age": 19,
  "student_number": "A23-25524",
  "course": "BS Information Technology",
  "year_level": 1
}
```

## cURL Examples

Create:

```bash
curl -X POST http://127.0.0.1:8000/api/students/ \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "Mike Andrei",
    "last_name": "Gomez",
    "email": "mikeandrei.gomez@example.com",
    "age": 19,
    "student_number": "A23-25524",
    "course": "BS Information Technology",
    "year_level": 1
  }'
```

List all:

```bash
curl http://127.0.0.1:8000/api/students/
```

Get one:

```bash
curl http://127.0.0.1:8000/api/students/1/
```

Update:

```bash
curl -X PUT http://127.0.0.1:8000/api/students/1/ \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "Kurt",
    "last_name": "Laja",
    "email": "kurt.laja@example.com",
    "age": 21,
    "student_number": "A23-25525",
    "course": "BS Computer Science",
    "year_level": 3
  }'
```

Delete:

```bash
curl -X DELETE http://127.0.0.1:8000/api/students/1/
```

```json
{
  "message": "No students found."
}
```

