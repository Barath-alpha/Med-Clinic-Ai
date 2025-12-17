from flask import Blueprint, request, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from models.user import User
import logging
from email_validator import validate_email, EmailNotValidError

logger = logging.getLogger(__name__)
auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    try:
        data = request.json
        name = data.get('name')
        email = data.get('email')
        password = data.get('password')
        
        # Validation
        if not name or not email or not password:
            return jsonify({'success': False, 'error': 'Missing required fields'}), 400
            
        try:
            validate_email(email)
        except EmailNotValidError:
            return jsonify({'success': False, 'error': 'Invalid email address'}), 400
            
        # Check if user exists
        if User.find_by_email(email):
            return jsonify({'success': False, 'error': 'Email already registered'}), 400
            
        # Create user
        user = User.create(name, email, password)
        login_user(user)
        
        return jsonify({
            'success': True, 
            'message': 'Registration successful',
            'user': {'name': user.name, 'email': user.email}
        }), 201
        
    except Exception as e:
        logger.error(f"Registration error: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.json
        email = data.get('email')
        password = data.get('password')
        
        if not email or not password:
            return jsonify({'success': False, 'error': 'Missing email or password'}), 400
            
        user = User.find_by_email(email)
        
        if user and user.check_password(password):
            login_user(user)
            return jsonify({
                'success': True,
                'message': 'Login successful',
                'user': {'name': user.name, 'email': user.email}
            }), 200
        
        return jsonify({'success': False, 'error': 'Invalid email or password'}), 401
        
    except Exception as e:
        logger.error(f"Login error: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@auth_bp.route('/logout', methods=['POST'])
@login_required
def logout():
    """Logout user"""
    logout_user()
    return jsonify({'success': True, 'message': 'Logged out successfully'}), 200

@auth_bp.route('/status', methods=['GET'])
def auth_status():
    """Check authentication status"""
    if current_user.is_authenticated:
        return jsonify({
            'authenticated': True,
            'user': {'name': current_user.name, 'email': current_user.email}
        })
    return jsonify({'authenticated': False})
