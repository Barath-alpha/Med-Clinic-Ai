from flask import Flask, send_from_directory
from flask_cors import CORS
from config import Config
from database import db_manager
import logging
import os

# Import routes
from routes.patient_routes import patient_bp
from routes.diagnosis_routes import diagnosis_bp
from routes.emergency_routes import emergency_bp
from routes.insurance_routes import insurance_bp
from routes.auth_routes import auth_bp
from routes.lab_report_routes import lab_report_bp
from routes.profile_routes import profile_bp
from routes.chat_routes import chat_bp
from routes.medicine_routes import medicine_bp
from routes.subscription_routes import subscription_bp
from models.user import User
from flask_login import LoginManager, current_user
from flask_bcrypt import Bcrypt

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create Flask app
app = Flask(__name__, static_folder='static')
app.config.from_object(Config)

# Enable CORS
CORS(app)

# Initialize extensions
bcrypt = Bcrypt(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'auth.login'

@login_manager.user_loader
def load_user(user_id):
    return User.find_by_id(user_id)

# Initialize database connection

try:
    db_manager.connect()
    logger.info("Database connected successfully")
except Exception as e:
    logger.error(f"Failed to connect to database: {str(e)}")

# Register blueprints
app.register_blueprint(patient_bp, url_prefix='/api/patient')
app.register_blueprint(diagnosis_bp, url_prefix='/api/diagnosis')
app.register_blueprint(emergency_bp, url_prefix='/api/emergency')
app.register_blueprint(insurance_bp, url_prefix='/api/insurance')
app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(lab_report_bp, url_prefix='/api/lab-report')
app.register_blueprint(profile_bp, url_prefix='/api')
app.register_blueprint(chat_bp, url_prefix='/api/chat')
app.register_blueprint(medicine_bp, url_prefix='/api/medicine')
app.register_blueprint(subscription_bp, url_prefix='/api/subscription')

# Serve static files
@app.route('/')
def index():
    """Serve the main page"""
    if not current_user.is_authenticated:
        return send_from_directory('static', 'auth.html')
    return send_from_directory('static', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    """Serve static files"""
    if os.path.exists(os.path.join('static', path)):
        return send_from_directory('static', path)
    return send_from_directory('static', 'index.html')

# Error handlers
@app.errorhandler(404)
def not_found(error):
    return {'success': False, 'error': 'Resource not found'}, 404

@app.errorhandler(500)
def internal_error(error):
    return {'success': False, 'error': 'Internal server error'}, 500

# Health check endpoint
@app.route('/health')
def health_check():
    """Health check endpoint"""
    return {
        'status': 'healthy',
        'database': 'connected' if db_manager._db is not None else 'disconnected'
    }

if __name__ == '__main__':
    # Create upload directory
    os.makedirs(Config.UPLOAD_FOLDER, exist_ok=True)
    
    logger.info(f"Starting server on {Config.HOST}:{Config.PORT}")
    try:
        app.run(
            host=Config.HOST,
            port=Config.PORT,
            debug=Config.DEBUG,
            use_reloader=False
        )
    except SystemExit:
        pass
    