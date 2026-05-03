# BetterSub - Smart Subscription Manager

A clean, robust, and beginner-friendly subscription tracking application built for the Better Associate Software Engineer assessment.

## Key Technical Decisions

### 1. Interface Safety (Pydantic)
Even though the project is beginner-friendly, I prioritized **Interface Safety** by using Pydantic on the backend. This ensures that the API rejects invalid data (e.g., negative prices or malformed dates) before it ever touches the database, providing clear error messages to the frontend.

### 2. Simplicity & Readability (Flat Structure)
I chose a flat file structure for both the backend and frontend. This avoids deep nesting, making the codebase easy to navigate and understand for any developer, while still maintaining a clear separation between data models, validation schemas, and business logic.

### 3. Observability (Logging & Error Handling)
Failures are made visible through a global error handler in Flask that logs exceptions and returns consistent JSON responses. This aligns with the "Observability" requirement of the assessment.

### 4. Rich Aesthetics (Vanilla CSS)
Instead of using a heavy CSS framework, I used Vanilla CSS with modern variables and glassmorphism effects. This demonstrates a strong grasp of design fundamentals and performance.

### 5. Correctness (Automated Testing)
Unit tests in `backend/tests.py` cover the core business logic, including the spending summary calculation and validation rules.

## Tech Stack
- **Backend**: Python, Flask, SQLAlchemy (SQLite), Pydantic
- **Frontend**: React (Vite), Axios, Lucide-React
- **Styling**: Vanilla CSS (Custom Design System)

## How to Run

### Backend
1. `cd backend`
2. `source venv/bin/activate`
3. `pip install -r requirements.txt`
4. `python app.py` (Runs on http://localhost:5001)

### Frontend
1. `cd frontend`
2. `npm install`
3. `npm run dev` (Runs on http://localhost:5173)

## Running Tests
- Backend: `pytest backend/tests.py`
