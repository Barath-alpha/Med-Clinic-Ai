from flask import Blueprint, jsonify, request
from flask_login import login_required, current_user
from database import get_database
from bson import ObjectId
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)
subscription_bp = Blueprint('subscription', __name__)

@subscription_bp.route('/status', methods=['GET'])
@login_required
def get_status():
    """Get current user's subscription status"""
    try:
        return jsonify({
            'success': True,
            'plan': current_user.subscription_plan,
            'status': current_user.subscription_status,
            'is_active': current_user.is_subscription_active,
            'trial_end_date': current_user.trial_end_date.isoformat() if current_user.trial_end_date else None,
            'subscription_end_date': current_user.subscription_end_date.isoformat() if current_user.subscription_end_date else None
        })
    except Exception as e:
        logger.error(f"Error getting subscription status: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@subscription_bp.route('/upgrade', methods=['POST'])
@login_required
def upgrade():
    """Upgrade user's subscription plan (Mock)"""
    try:
        data = request.json
        plan = data.get('plan') # 'weekly', 'monthly', 'annual'
        
        if plan not in ['weekly', 'monthly', 'annual']:
            return jsonify({'success': False, 'error': 'Invalid plan selected'}), 400
            
        now = datetime.utcnow()
        if plan == 'weekly':
            end_date = now + timedelta(days=7)
        elif plan == 'monthly':
            end_date = now + timedelta(days=30)
        elif plan == 'annual':
            end_date = now + timedelta(days=365)
            
        db = get_database()
        db.users.update_one(
            {'_id': ObjectId(current_user.id)},
            {
                '$set': {
                    'subscription_plan': plan,
                    'subscription_end_date': end_date,
                    'is_trial': False # Just in case we track this
                }
            }
        )
        
        return jsonify({
            'success': True,
            'message': f'Successfully upgraded to {plan.capitalize()} plan',
            'plan': plan,
            'end_date': end_date.isoformat()
        })
        
    except Exception as e:
        logger.error(f"Error upgrading subscription: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500
