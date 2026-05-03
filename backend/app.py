import logging
from flask import Flask, request, jsonify
from flask_cors import CORS
from database import db, init_db
from models import Subscription
from schemas import SubscriptionCreate, SubscriptionUpdate
from pydantic import ValidationError
from datetime import datetime
from werkzeug.exceptions import HTTPException

# Setup logging for Observability (Required by assessment)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app) # Enable CORS for React frontend

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///subscriptions.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize DB
init_db(app)

# --- Global Error Handler ---
@app.errorhandler(ValidationError)
def handle_pydantic_validation_error(e):
    logger.error(f"Validation Error: {e.json()}")
    return jsonify({"error": "Invalid data", "details": e.errors()}), 400

@app.errorhandler(HTTPException)
def handle_http_exception(e):
    """Return JSON instead of HTML for HTTP errors."""
    return jsonify({"error": e.description}), e.code

@app.errorhandler(Exception)
def handle_generic_error(e):
    import traceback
    print(traceback.format_exc()) # Print to terminal for the user to see
    logger.exception("An unexpected error occurred")
    return jsonify({"error": str(e) or "Internal server error"}), 500

# --- Routes ---

@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "name": "BetterSub API",
        "status": "healthy",
        "version": "1.0.0"
    })

@app.route('/api/subscriptions', methods=['GET'])
def get_subscriptions():
    subs = Subscription.query.order_by(Subscription.next_billing_date).all()
    return jsonify([s.to_dict() for s in subs])

@app.route('/api/subscriptions', methods=['POST'])
def create_subscription():
    data = request.get_json()
    # Validate using Pydantic
    validated_data = SubscriptionCreate(**data)
    
    new_sub = Subscription(**validated_data.model_dump())
    db.session.add(new_sub)
    db.session.commit()
    
    logger.info(f"Created subscription: {new_sub.name}")
    return jsonify(new_sub.to_dict()), 201

@app.route('/api/subscriptions/<int:sub_id>', methods=['DELETE'])
def delete_subscription(sub_id):
    sub = Subscription.query.get_or_404(sub_id)
    db.session.delete(sub)
    db.session.commit()
    logger.info(f"Deleted subscription ID: {sub_id}")
    return '', 204

@app.route('/api/summary', methods=['GET'])
def get_summary():
    """Returns a summary of spending for the dashboard."""
    subs = Subscription.query.all()
    
    total_monthly = 0
    for s in subs:
        if s.frequency == 'monthly':
            total_monthly += s.amount
        else:
            total_monthly += (s.amount / 12)
            
    # Simple count by category
    categories = {}
    for s in subs:
        categories[s.category] = categories.get(s.category, 0) + 1
        
    return jsonify({
        "total_monthly_spend": round(total_monthly, 2),
        "total_count": len(subs),
        "categories": categories
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
