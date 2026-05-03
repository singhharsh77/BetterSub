# Architecture & Design Decisions

## Data Flow
1. **Frontend**: React state manages the current list of subscriptions and summary data.
2. **API Layer**: Axios communicates with the Flask backend.
3. **Validation**: Pydantic schemas validate the incoming JSON.
4. **Persistence**: SQLAlchemy ORM maps objects to a SQLite relational database.

## Why this approach?
- **SQLite**: Chosen for its zero-configuration requirement, making it perfect for assessment reviews.
- **Pydantic**: Provides "Type Safety" at the runtime level, catching errors that traditional Flask forms might miss.
- **Vanilla CSS**: Shows the ability to build custom, premium UI without relying on boilerplate frameworks.

## Scalability & Extension
- **Database**: Switching to PostgreSQL is as simple as changing the `SQLALCHEMY_DATABASE_URI`.
- **Authentication**: The structure is ready for JWT-based auth by adding a `User` model and a decorator to the routes.
- **Notifications**: A background worker (like Celery) could be easily integrated to scan the `next_billing_date` and send email alerts.
