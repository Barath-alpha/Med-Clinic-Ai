from flask_login import UserMixin
from database import get_database
from bson import ObjectId
from flask_bcrypt import generate_password_hash, check_password_hash
from datetime import datetime

class User(UserMixin):
    def __init__(self, user_data):
        self.user_data = user_data
        self.id = str(user_data.get('_id'))
        self.email = user_data.get('email')
        self.name = user_data.get('name')
        
        # Health profile fields
        self.age = user_data.get('age')
        self.blood_group = user_data.get('blood_group')
        self.allergies = user_data.get('allergies', [])
        self.chronic_conditions = user_data.get('chronic_conditions', [])
        self.current_medications = user_data.get('current_medications', [])
        self.emergency_contact = user_data.get('emergency_contact', {'name': '', 'phone': ''})
        
    @staticmethod
    def create(name, email, password):
        """Create a new user"""
        password_hash = generate_password_hash(password).decode('utf-8')
        
        user_data = {
            'name': name,
            'email': email,
            'password': password_hash,
            'created_at': datetime.utcnow(),
            'is_active': True,
            'age': None,
            'blood_group': None,
            'allergies': [],
            'chronic_conditions': [],
            'current_medications': [],
            'emergency_contact': {'name': '', 'phone': ''}
        }
        
        db = get_database()
        result = db.users.insert_one(user_data)
        user_data['_id'] = result.inserted_id
        
        return User(user_data)
    
    @staticmethod
    def find_by_email(email):
        """Find user by email"""
        db = get_database()
        user_data = db.users.find_one({'email': email})
        if user_data:
            return User(user_data)
        return None
    
    @staticmethod
    def find_by_id(user_id):
        """Find user by ID"""
        try:
            db = get_database()
            user_data = db.users.find_one({'_id': ObjectId(user_id)})
            if user_data:
                return User(user_data)
        except:
            pass
        return None
        
    def check_password(self, password):
        """Verify password"""
        return check_password_hash(self.user_data.get('password'), password)
