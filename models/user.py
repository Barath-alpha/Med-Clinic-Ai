from flask_login import UserMixin
from database import get_database
from bson import ObjectId
from flask_bcrypt import generate_password_hash, check_password_hash
from datetime import datetime, timedelta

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
        
        # Subscription fields
        self.subscription_plan = user_data.get('subscription_plan', 'trial')
        self.trial_start_date = user_data.get('trial_start_date')
        self.trial_end_date = user_data.get('trial_end_date')
        self.subscription_end_date = user_data.get('subscription_end_date')

    @property
    def is_subscription_active(self):
        """Check if user has an active subscription or trial"""
        now = datetime.utcnow()
        
        # Check paid subscription first
        if self.subscription_plan in ['weekly', 'monthly', 'annual'] and self.subscription_end_date:
            if self.subscription_end_date > now:
                return True
                
        # Fallback to trial
        if self.subscription_plan == 'trial' and self.trial_end_date:
            if self.trial_end_date > now:
                return True
                
        return False

    @property
    def subscription_status(self):
        """Get human readable subscription status"""
        if not self.is_subscription_active:
            return "Expired"
        
        if self.subscription_plan == 'trial':
            now = datetime.utcnow()
            days_left = (self.trial_end_date - now).days
            return f"Trial ({max(0, days_left)} days left)"
            
        return self.subscription_plan.capitalize()
        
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
            'emergency_contact': {'name': '', 'phone': ''},
            'subscription_plan': 'trial',
            'trial_start_date': datetime.utcnow(),
            'trial_end_date': datetime.utcnow().replace(hour=23, minute=59, second=59) + timedelta(days=15),
            'subscription_end_date': None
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
