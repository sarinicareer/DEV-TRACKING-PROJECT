# DevTrack - Issue Tracking Backend

## Overview

DevTrack is a lightweight backend API for tracking engineering issues. It allows users to create reporters, file issues, assign priorities, and track issue status. The system is designed as a simplified version of an issue tracking tool like GitHub Issues.

This project demonstrates object-oriented design, REST API development, and file-based data persistence using Django and Django REST Framework.

---

## Tech Stack

* Python 3.x
* Django
* Django REST Framework
* JSON (file-based storage)

---

## Project Structure

```
devtrack/
│
├── manage.py
├── requirements.txt
├── devtrack/
│   ├── settings.py
│   ├── urls.py
│
└── issues/
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── issues.json
    └── reporters.json
```

---

## Setup Instructions

### 1. Clone the Repository

```
git clone <repository-url>
cd devtrack
```

### 2. Create Virtual Environment

```
python -m venv env
env\Scripts\activate   (Windows)
```

### 3. Install Dependencies

```
pip install -r requirements.txt
```

### 4. Apply Migrations (Optional)

```
python manage.py migrate
```

### 5. Run the Server

```
python manage.py runserver
```

The application will be available at:

```
http://127.0.0.1:8000/
```

---

## API Endpoints

### Reporter Endpoints

Create a Reporter
POST `/api/reporters/`

Get All Reporters
GET `/api/reporters/`

Get Reporter by ID
GET `/api/reporters/?id=<id>`

---

### Issue Endpoints

Create an Issue
POST `/api/issues/`

Get All Issues
GET `/api/issues/`

Get Issue by ID
GET `/api/issues/?id=<id>`

Filter Issues by Status
GET `/api/issues/?status=<status>`

