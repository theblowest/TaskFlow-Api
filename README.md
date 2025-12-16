<div align="center">

# 🚀 TaskFlow API

[![Python](https://img.shields.io/badge/Python-3.11-3776ab?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=flat-square&logo=fastapi)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-15-336791?style=flat-square&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?style=flat-square&logo=docker&logoColor=white)](https://www.docker.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

**Production-Ready Task Management & Analytics API**

*SaaS-oriented REST API with intelligent prioritization system and real-time productivity analytics*

[Documentation](#-api-documentation) • [Quick Start](#-getting-started) • [Features](#-key-features) • [Tech Stack](#-tech-stack)

</div>

---

## 🛠️ Tech Stack

<table>
<tr>
<td width="50%">
<b>Backend</b>
<ul>
<li><a href="https://fastapi.tiangolo.com/">FastAPI</a> (Python 3.12) - Modern async framework</li>
<li><a href="https://www.sqlalchemy.org/">SQLAlchemy 2.0</a> - ORM with async support</li>
<li><a href="https://alembic.sqlalchemy.org/">Alembic</a> - Database migrations</li>
<li><a href="https://magicstack.github.io/asyncpg/">AsyncPG</a> - Async PostgreSQL driver</li>
</ul>
</td>
<td width="50%">
<b>Infrastructure</b>
<ul>
<li><a href="https://www.postgresql.org/">PostgreSQL 15</a> - Relational database</li>
<li><a href="https://www.docker.com/">Docker & Compose</a> - Containerization</li>
<li><a href="https://docs.pydantic.dev/">Pydantic V2</a> - Data validation</li>
<li>JWT + OAuth2 - Authentication & security</li>
</ul>
</td>
</tr>
</table>

---

## ✨ Key Features

### 🔐 Authentication & Security
* **JWT Auth:** Secure access and refresh token mechanisms with automatic token refresh
* **Password Security:** Industry-standard `bcrypt` hashing with salt
* **RBAC (Role-Based Access Control):**
    * `👤 User`: Isolated task management - only their own tasks
    * `👑 Admin`: Full system access with global user & task oversight

### 📝 Smart Task Management
* **Complete CRUD:** Full task lifecycle management
* **Smart Filtering:** Filter by status, priority, deadline, and date range
* **⚡ Auto-Prioritization:** Automatically elevates task priority to `HIGH` when deadline is within 24 hours
* **Status Tracking:** draft → pending → completed → archived

### 📊 Advanced Analytics
* **Productivity Heatmap:** GitHub-style contribution graph (last 7 days)
* **Real-time Stats:** Live counters for completed, pending, and overdue tasks
* **Performance Insights:** Task completion rates and trends

---

## 🚀 Getting Started

### Prerequisites

<div>

```
✓ Docker & Docker Compose installed
✓ Git
✓ Optional: Python 3.12 (for local development)
```

</div>

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/taskflow-api.git
cd taskflow-api
```

### 2. Configure Environment

Create a `.env` file in the root directory:

```bash
cp .env.example .env
```

> **Note:** The default settings in `.env.example` are configured for Docker.

### 3. Run with Docker

Start the application and database containers:

```bash
docker-compose up --build
```

- **API:** http://localhost:8000
- **PostgreSQL:** localhost:5432

---

## 📖 API Documentation

The API comes with interactive **Swagger UI** documentation. Once running, visit:

👉 **[http://localhost:8000/docs](http://localhost:8000/docs)**

### Quick Test Flow

1. **Register** a new user at `POST /auth/register`
2. **Login** at `POST /auth/login` to get an access token
3. Click the **Authorize** button (⚙️ top right) and paste your token
4. **Create a task** at `POST /tasks/`
5. **View analytics** at `GET /stats/`

---

## 📂 Project Structure

```
taskflow_api/
├── app/
│   ├── api/              # Route handlers (Auth, Tasks, Admin, Stats)
│   ├── core/             # Config & Security (JWT, Hashing)
│   ├── db/               # Database session & Base models
│   ├── models/           # SQLAlchemy Database Models
│   └── schemas/          # Pydantic Schemas (Request/Response)
├── migrations/           # Alembic migration scripts
├── alembic.ini
├── docker-compose.yml
├── Dockerfile
├── entrypoint.sh
├── requirements.txt
└── README.md
```

---

## 🔧 Environment Variables

Create `.env` file with the following variables:

| Variable | Description | Default |
|----------|-------------|---------|
| `POSTGRES_SERVER` | Database host (use `db` for Docker, `localhost` for local) | `db` |
| `POSTGRES_USER` | Database username | `postgres` |
| `POSTGRES_PASSWORD` | Database password | - |
| `POSTGRES_DB` | Database name | `taskflow` |
| `SECRET_KEY` | Secret key for JWT encoding | - |
| `ALGORITHM` | Encryption algorithm | `HS256` |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time | `30` |

---

## 🛠️ Development

### Local Setup (without Docker)

1. Create a Python virtual environment:
```bash
python3.11 -m venv venv
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Set up the database:
```bash
alembic upgrade head
```

4. Run the server:
```bash
uvicorn app.main:app --reload
```

### Database Migrations

Create a new migration:
```bash
alembic revision --autogenerate -m "Description"
```

Apply migrations:
```bash
alembic upgrade head
```

---

## 🧪 API Endpoints

<details>
<summary><b>Authentication</b></summary>

- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login and get tokens
- `POST /auth/refresh` - Refresh access token

</details>

<details>
<summary><b>Tasks</b></summary>

- `GET /tasks/` - List user's tasks
- `POST /tasks/` - Create a new task
- `GET /tasks/{id}` - Get task details
- `PUT /tasks/{id}` - Update a task
- `DELETE /tasks/{id}` - Delete a task

</details>

<details>
<summary><b>Admin</b></summary>

- `GET /admin/users` - List all users
- `GET /admin/tasks` - List all tasks

</details>

<details>
<summary><b>Analytics</b></summary>

- `GET /stats/` - Get productivity stats and heatmap

</details>

---

## 📋 Example Usage

### Register User
```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"secure_password"}'
```

### Create Task
```bash
curl -X POST "http://localhost:8000/tasks/" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title":"Learn FastAPI","description":"Complete FastAPI course","priority":"HIGH"}'
```

---

## 🐳 Docker Compose Services

| Service | Port | Purpose |
|---------|------|---------|
| `web` | `8000` | FastAPI application |
| `db` | `5432` | PostgreSQL database |

---

## 📝 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

Developed as a **Portfolio Project** demonstrating clean architecture and modern backend practices.

**Key Highlights:**
- ✅ Production-ready code
- ✅ Comprehensive error handling
- ✅ Role-based access control
- ✅ Real-time analytics
- ✅ Docker containerization
- ✅ Database migrations
- ✅ Type hints & documentation

---

<div align="center">

### ⭐ If you found this helpful, please consider starring the repo!

[⬆ Back to top](#-taskflow-api)

</div>