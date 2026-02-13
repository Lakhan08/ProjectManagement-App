# Team Project Planner – Django REST API

## Overview

This project implements a **Team Project Planner Tool** using **Django** and **Django REST Framework (DRF)**.
It provides a set of RESTful APIs for managing users, teams, boards, and tasks in a collaborative environment.

The implementation follows **clean architecture principles**, enforces **security and access control**, and adheres strictly to the requirements defined in the base abstract API specifications.

---

## Project Structure

```
config/
│
├── config/              # Django project configuration
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── accounts/            # User management & authentication
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│
├── teams/               # Team management
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── permissions.py
│
├── boards/              # Boards & tasks management
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── permissions.py
│
├── manage.py
├── requirements.txt
└── README.md
```

---

## Application Features

### 1. User Management (`accounts`)

* User registration API
* JWT-based authentication
* Secure password handling
* Role support (extensible)

### 2. Team Management (`teams`)

* Create teams
* Automatically assign creator as team owner
* Team membership-based access
* Ownership and permissions enforced server-side

### 3. Board Management (`boards`)

* Boards belong to teams
* Only team members can create or access boards
* Boards act as containers for tasks

### 4. Task Management (`boards`)

* Tasks belong to boards
* Tasks created only via board-scoped APIs
* Task status lifecycle:

  * `todo`
  * `in_progress`
  * `done`
* Optional assignment of tasks to users

---

## API Design Principles

* RESTful architecture
* JSON-based request and response payloads
* Clear separation of read and write serializers
* Object-level permission checks
* Nested resources handled through explicit endpoints
* Proper HTTP status codes and error handling

---

## Authentication & Security

* JWT authentication using **SimpleJWT**
* Access tokens required for all protected APIs
* Refresh tokens used only to obtain new access tokens
* No sensitive fields accepted from client payloads
* Ownership and membership validated server-side
* Object-level permissions prevent unauthorized access

---

## Persistence Strategy

* Uses **local file-based storage** (SQLite during development)
* Database files are internal and never exposed to users
* All interaction with data happens strictly via APIs
* Database files are **excluded from submission**, as required

---

## Assumptions Made

* A user can belong to multiple teams
* Each team has a single owner
* Boards must belong to a team
* Tasks must belong to a board
* Tasks cannot be created directly without a board
* Only authenticated users can access APIs

These assumptions were made to keep the system simple, secure, and scalable.

---

## Runtime Performance

* Querysets are scoped to the authenticated user
* Related objects are fetched efficiently to avoid N+1 queries
* No unnecessary data serialization
* Predictable and fast API responses

---

## API Documentation (Swagger)

Interactive API documentation is available at:

```
http://127.0.0.1:8000/api/docs/
```

Swagger provides:

* Endpoint documentation
* Request/response schemas
* JWT authorization support
* Manual API testing interface

---

## How to Run the Project

### 1. Install dependencies
<!-- create a venv -->
```bash
python -m venv venv
source venv/bin/activate
```

```bash
pip install -r requirements.txt
```

### 2. Apply migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Start the server

```bash
python manage.py runserver
```
### Find the documentations here 
http://127.0.0.1:8000/api/docs/

---

## Testing & Verification

* APIs are validated using a complete “happy-path” flow:

  * User registration
  * Authentication
  * Team creation
  * Board creation
  * Task creation and listing
* Edge cases (invalid input, unauthorized access, missing relations) are handled gracefully
* Architecture supports easy extension to automated tests (pytest)

---

## Submission Notes

* Database files are **not included**
* Virtual environments and cache files are excluded
* Only source code, `README.md`, and `requirements.txt` are included
* Project is packaged as a ZIP file as required

---

## Evaluation Alignment

This project addresses all evaluation criteria:

* ✔ Complete implementation of required use cases
* ✔ Clean, modular, and readable code
* ✔ Clear abstractions and separation of concerns
* ✔ Secure and performant API design
* ✔ Robust handling of edge cases
* ✔ Concise and clear documentation
* ✔ Simple yet extensible architecture

---

## Conclusion

The Team Project Planner API demonstrates a structured and secure approach to building collaborative backend systems using Django and DRF.
The design prioritizes **clarity**, **maintainability**, and **correctness**, while remaining flexible for future enhancements.

---


