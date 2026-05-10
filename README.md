# Smart Task Manager

A full-stack task management web application built using Flask, PostgreSQL, REST APIs, Pandas, NumPy, and WebSockets.

---

# Features

- User Authentication (Register/Login)
- Add, Update, Delete Tasks
- Task Priority Management
- Task Status Tracking
- Dashboard Analytics
- REST APIs
- PostgreSQL Integration
- Responsive Bootstrap UI
- Flask-SocketIO Integration
- Pandas & NumPy Analytics

---

# Tech Stack

## Backend
- Flask
- Flask-SQLAlchemy
- Flask-Login
- Flask-Migrate
- Flask-SocketIO

## Database
- PostgreSQL

## Frontend
- HTML
- CSS
- Bootstrap 5
- Jinja2

## Data Analytics
- Pandas
- NumPy

---

# Project Structure

```bash
smart-task-manager/
│
├── app/
│   ├── static/
│   ├── templates/
│   ├── analytics.py
│   ├── auth.py
│   ├── config.py
│   ├── models.py
│   ├── routes.py
│   ├── socket_events.py
│   └── __init__.py
│
├── migrations/
├── requirements.txt
├── run.py
├── schema.sql
├── README.md
└── .gitignore
```

---

# Setup & Installation

## 1. Clone Repository

```bash
git clone https://github.com/Poorvikabhatia/smart-task-manager.git
cd smart-task-manager
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

---

## 3. Activate Virtual Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## 4. Install Required Packages

```bash
pip install -r requirements.txt
```

---

# PostgreSQL Database Setup

## Create Database

Open PostgreSQL and run:

```sql
CREATE DATABASE task_manager_db;
```

---

## Configure Database URI

Open:

```bash
app/config.py
```

Add:

```python
class Config:
    SECRET_KEY = 'secretkey123'

    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:yourpassword@localhost/task_manager_db'

    SQLALCHEMY_TRACK_MODIFICATIONS = False
```

Replace:
- `yourpassword` with your PostgreSQL password

---

# Database Migration Commands

Run these commands one by one:

```bash
flask db init
```

```bash
flask db migrate -m "Initial migration"
```

```bash
flask db upgrade
```

---

# Run the Project

```bash
python run.py
```

Open browser:

```bash
http://127.0.0.1:5000
```

---

# REST API Endpoints

## Get All Tasks

```http
GET /api/tasks
```

---

## Add Task

```http
POST /api/add_task
```

---

## Update Task

```http
PUT /api/update_task/<id>
```

---

## Delete Task

```http
DELETE /api/delete_task/<id>
```

---

# Project Demo Video

Drive Link: [Watch Demo Video](https://drive.google.com/file/d/1V5_AH75C23ZtHAGIKgVUWC7o6UYc8Yu0/view?usp=sharing)

---

# Dashboard Analytics

The application uses Pandas and NumPy for:

- Total Tasks Calculation
- Completed Tasks Analysis
- Pending Tasks Analysis
- Completion Percentage Calculation

---

# Future Improvements

- Dark Mode
- Task Reminders
- Email Notifications
- Drag & Drop Tasks
- Deployment on Cloud

---
