from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from database import get_database
from bson import ObjectId
import logging

logger = logging.getLogger(__name__)

profile_bp = Blueprint('profile', __name__)

@profile_bp.route('/profile', methods=['GET'])
@login_required
def get_profile():
    """Get current user's profile"""
    try:
        db = get_database()
        user_data = db.users.find_one({'_id': ObjectId(current_user.id)})
        
        if not user_data:
            return jsonify({'error': 'User not found'}), 404
        
        # Return profile data
        profile = {
            'email': user_data.get('email'),
            'name': user_data.get('name', ''),
            'age': user_data.get('age'),
            'blood_group': user_data.get('blood_group'),
            'allergies': user_data.get('allergies', []),
            'chronic_conditions': user_data.get('chronic_conditions', []),
            'current_medications': user_data.get('current_medications', []),
            'emergency_contact': user_data.get('emergency_contact', {'name': '', 'phone': ''})
        }
        
        return jsonify({'success': True, 'profile': profile})
        
    except Exception as e:
        logger.error(f"Error getting profile: {str(e)}")
        return jsonify({'error': str(e)}), 500

@profile_bp.route('/profile', methods=['PUT'])
@login_required
def update_profile():
    """Update current user's profile"""
    try:
        data = request.json
        db = get_database()
        
        # Build update document
        update_data = {}
        
        if 'name' in data:
            update_data['name'] = data['name']
        if 'age' in data:
            update_data['age'] = int(data['age']) if data['age'] else None
        if 'blood_group' in data:
            update_data['blood_group'] = data['blood_group']
        if 'allergies' in data:
            # Handle both string (comma-separated) and list
            if isinstance(data['allergies'], str):
                update_data['allergies'] = [a.strip() for a in data['allergies'].split(',') if a.strip()]
            else:
                update_data['allergies'] = data['allergies']
        if 'chronic_conditions' in data:
            if isinstance(data['chronic_conditions'], str):
                update_data['chronic_conditions'] = [c.strip() for c in data['chronic_conditions'].split(',') if c.strip()]
            else:
                update_data['chronic_conditions'] = data['chronic_conditions']
        if 'current_medications' in data:
            if isinstance(data['current_medications'], str):
                update_data['current_medications'] = [m.strip() for m in data['current_medications'].split(',') if m.strip()]
            else:
                update_data['current_medications'] = data['current_medications']
        if 'emergency_contact' in data:
            update_data['emergency_contact'] = data['emergency_contact']
        
        # Update user in database
        result = db.users.update_one(
            {'_id': ObjectId(current_user.id)},
            {'$set': update_data}
        )
        
        if result.modified_count > 0:
            logger.info(f"Profile updated for user: {current_user.email}")
            return jsonify({'success': True, 'message': 'Profile updated successfully'})
        else:
            return jsonify({'success': True, 'message': 'No changes made'})
            
    except Exception as e:
        logger.error(f"Error updating profile: {str(e)}")
        return jsonify({'error': str(e)}), 500
