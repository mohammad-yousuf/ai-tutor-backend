# AI Tutor Backend

A modular, extensible backend for an AI-powered tutoring platform. Built with **FastAPI**, it supports chat-based learning, lesson management, agent-based tasks, and both YouTube and PDF course content. Designed for scalability and easy integration with modern frontend frameworks.

---

## Features

- **FastAPI**: High-performance async Python API framework
- **Modular Routers**: Clean separation for auth, chat, course, and agent endpoints
- **Async Database**: SQLAlchemy with async support
- **Agent Integration**: CrewAI-based agent orchestration
- **PDF & YouTube Lessons**: Chat and interact with both PDF and YouTube-based courses
- **Text-to-Speech**: Generate audio for slides/lessons
- **Swagger/OpenAPI Docs**: Auto-generated at `/docs`

---

## Prerequisites

- Python 3.11+
- [Poetry](https://python-poetry.org/) (recommended)

---

## Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/mohammad-yousuf/ai-tutor-backend.git
   cd ai-tutor-backend
   ```

2. **Create and activate a virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   - With Poetry (recommended):
     ```bash
     poetry install
     ```
   - Or with pip:
     ```bash
     pip install -r requirements.txt
     ```

4. **Initialize the database (if needed):**
   ```bash
   python initalize_db.py
   ```

5. **Start the backend server:**
   - With Poetry:
     ```bash
     poetry run uvicorn app.main:app --reload
     ```
   - Or with invoke (if configured):
     ```bash
     invoke backend.start
     ```

---

## Usage

- Access the API docs at: [http://localhost:8000/docs](http://localhost:8000/docs)
- Example lesson IDs:
  - YouTube: `824f5125-6da1-4c90-a7d3-383427d8db0d`
  - PDF: `1e39e695-1344-47f9-813b-ce325def8803`

---

## API Overview

### Auth (`/api/user`)
- `GET /me` — Get current user info (requires authentication)

### Chat (`/api/chat`)
- `POST /thread` — Create a new chat thread for a lesson
- `POST /message` — Add a message to a thread and get AI response

### Course (`/api/course`)
- `GET /lecture/slide/audio` — Generate audio for a lesson slide
- `GET /youtube-lessons` — List all YouTube-based lessons

### Agent (`/api/agent`)
- `POST /run-agent/` — Run a CrewAI agent with custom input

---

## Project Structure

- `app/` — Main FastAPI app and routers
- `alembic/` — Database migrations
- `js-course/` — Example PDF course files
- `tasks/` — Invoke tasks for dev automation
- `tests/` — Pytest-based tests

---

## Development

- Linting: `poetry run ruff .` or `invoke lint`
- Formatting: `poetry run black .` or `invoke format`
- Testing: `poetry run pytest` or `invoke test`

---

## License

MIT