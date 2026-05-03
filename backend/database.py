from flask_sqlalchemy import SQLAlchemy

# Initialize the database object. This doesn't connect to the DB yet.
# We keep it here so other files can import it without circular dependencies.
db = SQLAlchemy()

def init_db(app):
    """Initializes the database with the Flask app."""
    db.init_app(app)
    with app.app_context():
        # This creates the tables if they don't exist.
        # Simple and effective for beginner-friendly projects.
        db.create_all()
