# Trekking Management Application

A full-stack web application designed to digitize and manage trekking operations, from trek creation and staff assignment to participant registration, booking management and activity reporting.

Built using **Flask, Vue.js, SQLite, Redis and Celery**, the application provides a centralized platform with dedicated interfaces for Administrators, Trek Staff and Trekkers.

## Project Overview

The Trekking Management Application streamlines the end-to-end management of trekking events through a role-based system.

Administrators can create and manage trekking events, assign staff members, monitor bookings and generate activity reports. Trek Staff can manage their assigned treks, update availability and monitor registered participants. Trekkers can register, browse available treks, make bookings and track their booking history.

The application also incorporates Redis caching and Celery-based asynchronous processing to handle background operations without interrupting the user experience.

## Key Features

### 1. Administrator
- Administrative dashboard and activity overview.
- Create, update and manage trekking events.
- Assign staff members to trekking events.
- Manage registered users and staff.
- Monitor bookings and trek availability.
- Generate monthly trekking activity reports.

### 2. Trek Staff
- Dedicated staff dashboard.
- View assigned trekking events.
- Update trek details and availability.
- Manage trek status.
- Monitor registered participants.

### 3. Trekker
- User registration and JWT-based authentication.
- Browse available trekking events.
- Book trekking events.
- Track booking status.
- View booking history.
- Export booking history as CSV.

## Background Processing and Performance

The application uses Redis and Celery to support asynchronous operations and improve performance.

- **Redis Caching:** Caches frequently accessed API responses, including trekking listings.
- **Email Reminders:** Celery executes scheduled daily trek reminder emails.
- **Monthly Reports:** Generates HTML reports for administrators.
- **CSV Exports:** Processes booking history exports asynchronously.

## Technology Stack

| Layer | Technologies |
|---|---|
| Backend | Python, Flask |
| Frontend | Vue.js |
| UI Framework | Bootstrap 5 |
| Database | SQLite |
| ORM | SQLAlchemy |
| Authentication | Flask-JWT-Extended |
| API Communication | REST APIs, Axios |
| Frontend Routing | Vue Router |
| Caching | Redis |
| Background Processing | Celery |
| Email Services | Flask-Mail |
| Development SMTP | Mailtrap |
| Cross-Origin Requests | Flask-CORS |

## Application Architecture

The project follows a modular architecture that separates backend responsibilities into distinct components.

**Backend**
- `models.py` – Database models and relationships.
- `resources/` – REST API endpoints for authentication, administrators, staff and trekkers.
- `services/` – Business logic for different application roles.
- `utils/` – Reusable utilities and role-based access decorators.
- `extensions.py` – Flask extension initialization.
- `celery_factory.py` – Celery application integration.
- `tasks.py` – Background task definitions.
- `config.py` – Application configuration.

**Frontend**
- `components/` – Reusable navigation components.
- `router/` – Role-specific client-side routing.
- `services/` – API communication using Axios.
- `views/` – Application pages and dashboards for each user role.

## Database Design

The application uses SQLite with SQLAlchemy ORM and a relational database structure consisting of four primary entities:

- **Users:** Stores administrator, staff and trekker accounts, differentiated through a role field.
- **Staff Profiles:** Maintains staff-specific information linked to user accounts.
- **Treks:** Stores trekking event details, schedules, capacity, availability, assigned staff and status.
- **Bookings:** Records trek registrations, booking status, user associations and booking dates.

The database relationships and entity structure are illustrated in the Entity Relationship diagram included in the project report.

## Selected API Endpoints

| Method | Endpoint | Functionality |
|---|---|---|
| POST | `/api/auth/login` | User login |
| POST | `/api/auth/register` | Trekker registration |
| GET | `/api/admin/dashboard` | Admin dashboard |
| POST | `/api/admin/treks` | Create trek |
| GET | `/api/staff/treks` | View assigned treks |
| PUT | `/api/staff/treks/{id}` | Update trek |
| GET | `/api/trekker/treks` | Browse available treks |
| POST | `/api/trekker/bookings` | Book a trek |
| POST | `/api/trekker/export` | Export booking history |

## Project Documentation

The accompanying project report includes the application development approach, technology stack, database design, ER diagram and selected API endpoints.

## Learning Outcomes

This project provided practical experience in:

- Designing and developing a full-stack web application.
- Building RESTful APIs using Flask.
- Implementing JWT authentication and role-based access control.
- Designing relational database schemas and ORM relationships.
- Structuring backend applications using modular resources and services.
- Integrating Vue.js with Flask APIs.
- Implementing Redis caching.
- Scheduling and executing asynchronous tasks using Celery.
- Generating automated reports and CSV exports.

## Development Note

AI/LLM tools were used selectively as learning, debugging and implementation support. The project report estimates approximately 20% AI assistance across selected development areas.

---

**Author:** Ojas Jassi
