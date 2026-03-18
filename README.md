# Fitness Workout Tracker API 💪

A robust RESTful API built with FastAPI to help users track their fitness, manage workout plans, log exercise details, and generate progress reports. 

This project is based on the [Fitness Workout Tracker](https://roadmap.sh/projects/fitness-workout-tracker) challenge from roadmap.sh, implemented with a fully relational database architecture.

---

# 🚀 Tech Stack

| Category | Technology |
|--------|--------|
| Framework | **FastAPI** (High performance, easy to learn, fast to code) |
| ORM | **SQLModel** (SQLAlchemy + Pydantic under the hood) |
| Database | **MySQL (PyMySQL driver)** |
| Authentication | **JWT (JSON Web Tokens) with OAuth2 Password Bearer** |
| Data Validation | **Pydantic V2** |
| Server | **Uvicorn** |

---

# 🧠 Database Architecture

The system uses a **normalized relational database design** to prevent data redundancy and ensure data integrity:

- **User**  
  Stores user credentials and authentication details.

- **WorkoutPlan**  
  The parent table representing a workout session *(scheduled time, title, notes)*.

- **Exercise**  
  A catalog of available exercises *(e.g., Push Up, Squat, Plank)*.

- **Workout**  
  A junction table connecting **WorkoutPlan** and **Exercise**, storing session-specific metrics:
  - Sets
  - Repetitions
  - Weight

---

# ✨ Key Features

## 🔐 Authentication & Security

- User registration and secure login
- Password hashing
- JWT token generation
- Protected endpoints using **Bearer Token**

---

## 🏋️ Workout Management

- Create customized workout plans with **nested exercises in a single transaction**
- Update, retrieve, and delete workout plans
- Automatic validation for:
  - Scheduled dates
  - Timezones

---

## 📊 Analytics & Reporting

- Generate user-specific progress reports
- Track total workouts completed
- Calculate total training volume:

```
volume = weight × reps × sets
```

per exercise

---

# 🛠️ Local Setup & Installation

## 1️⃣ Prerequisites

- Python 3.10+
- MySQL Server running locally

---

## 2️⃣ Clone the Repository

```bash
git clone <https://github.com/dablank192/fitness-workout-tracker>
cd fitness-workout-tracker
```

---

## 3️⃣ Virtual Environment & Dependencies

```bash
python -m venv .venv
```

### Activate environment

**Windows:**
```bash
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4️⃣ Environment Variables Configuration

Create a `.env` file in the root directory:

```env
DB_USERNAME=root
DB_PASSWORD=your_mysql_password
DB_HOST=localhost
DB_PORT=3306
DB_NAME=fitness_workout_tracker

SECRET_KEY=your_super_secret_random_string_here
ALGORITHMS=HS256
TOKEN_TIME_EXPIRES_MINUTES=60
```

---

## 5️⃣ Run the Application

Start the FastAPI server:

```bash
fastapi dev app/main.py
```

> The database tables and initial exercise seed data will be automatically created on the first startup.

---

# 📖 API Documentation

Once the server is running, FastAPI automatically generates interactive API documentation:

- **Swagger UI:**  
  http://127.0.0.1:8000/docs  

- **ReDoc:**  
  http://127.0.0.1:8000/redoc  

---

## 🔑 Authentication Flow in Swagger UI

1. Click the **Authorize** button (🔒 icon) in `/docs`
2. Enter:
   - **username:** your registered email
   - **password:** your password
3. Click **Authorize**

FastAPI will automatically attach the JWT token to all protected requests.

---

# 🔍 Core API Endpoints Overview

| Method | Endpoint | Description | Auth Required |
|------|------|------|------|
| POST | `/v1/user/register` | Register a new user account | ❌ No |
| POST | `/v1/user/login` | Authenticate and retrieve JWT token | ❌ No |
| GET | `/v1/user/report` | Get workout progress and volume stats | ✅ Yes |
| POST | `/v1/workout/plan` | Create a new workout plan with exercises | ✅ Yes |
| GET | `/v1/workout/plan` | List all workout plans for current user | ✅ Yes |
| PUT | `/v1/workout/plan/{id}` | Update an existing workout plan | ✅ Yes |

---
