# Task/Project Management Tool (Flask)

## Table of Contents

1. Project Overview
2. Features
3. Technologies Used
4. Project Structure
5. Installation
6. Configuration
7. Database Setup
8. Running the Project
9. Usage
10. Screenshots
11. Future Enhancements
12. License

---

## Project Overview

The Task/Project Management Tool is a web application built using Flask that helps individuals and teams manage projects and tasks efficiently. Users can create projects, add tasks, track progress, and receive email notifications for new tasks.

This project is designed for intermediate Flask learners and introduces concepts such as user authentication, CRUD operations, email notifications, and template rendering.

## Features

* User Registration and Login
* Role-based User Authentication
* Create, Read, Update, Delete (CRUD) Projects and Tasks
* Task Status Tracking (To Do, In Progress, Done)
* Email Notifications for New Tasks
* Kanban-style task visualization
* Responsive and clean UI

## Technologies Used

* Python 3.x
* Flask
* Flask-SQLAlchemy
* Flask-Migrate
* Flask-WTF
* Flask-Login
* Flask-Mail
* SQLite (for local development)
* HTML/CSS/JavaScript

## Project Structure

```
flask_task_manager/
│
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   ├── forms.py
│   ├── email_utils.py
│   ├── static/
│   │   ├── css/style.css
│   │   └── js/kanban.js
│   └── templates/
│       ├── base.html
│       ├── index.html
│       ├── login.html
│       ├── register.html
│       ├── dashboard.html
│       ├── project.html
│       └── task.html
├── migrations/
├── venv/
├── config.py
├── run.py
└── requirements.txt
```

## Installation

1. Clone the repository:

```
git clone flask_project_management
cd flask_project_management
```

2. Create and activate a virtual environment:

```
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. Install dependencies:

```
pip install -r requirements.txt
```

## Configuration

1. Rename `.env.example` to `.env` or create environment variables.
2. Set the following environment variables:

```
SECRET_KEY=your_secret_key_here
EMAIL_USER=your_email@gmail.com
EMAIL_PASS=your_email_password
```

## Database Setup

1. Initialize the database:

```
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
```

## Running the Project

```
python run.py
```

Visit `http://127.0.0.1:5000/` in your browser.

## Usage

* Register a new user.
* Login with your credentials.
* Create projects and tasks.
* Track task status (To Do, In Progress, Done).
* Receive email notifications when a task is created.

## Screenshots

*(You can add screenshots here after running the app)*

## Future Enhancements

* Drag & drop Kanban board for tasks.
* REST API endpoints for mobile app integration.
* Push notifications for task updates.
* Multi-user project collaboration.
* Cloud deployment (Heroku / AWS).

## License

This project is licensed under the MIT License.
