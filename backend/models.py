from database import db
from datetime import datetime, timezone

class Subscription(db.Model):
    """
    Represents a recurring subscription (e.g., Netflix, Spotify).
    """
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    amount = db.Column(db.Float, nullable=False)
    currency = db.Column(db.String(10), default="USD")
    # Frequency: 'monthly' or 'yearly'
    frequency = db.Column(db.String(20), nullable=False, default="monthly")
    next_billing_date = db.Column(db.Date, nullable=False)
    category = db.Column(db.String(50), default="Entertainment")
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        """Converts the model instance to a dictionary for JSON responses."""
        return {
            "id": self.id,
            "name": self.name,
            "amount": self.amount,
            "currency": self.currency,
            "frequency": self.frequency,
            "next_billing_date": self.next_billing_date.isoformat(),
            "category": self.category,
            "created_at": self.created_at.isoformat()
        }
