from flask import Blueprint, request, jsonify
from services.gemini_service import GeminiService
import logging

chat_bp = Blueprint('chat', __name__)
logger = logging.getLogger(__name__)
gemini_service = GeminiService()

@chat_bp.route('/send', methods=['POST'])
def send_message():
    """Send a message to the AI chatbot"""
    try:
        data = request.json
        message = data.get('message')
        history = data.get('history', [])
        
        if not message:
            return jsonify({
                'success': False,
                'error': 'Message is required'
            }), 400
            
        # Get response from Gemini
        result = gemini_service.chat(message, history)
        
        return jsonify({
            'success': True,
            'response': result.get('response'),
            'history': result.get('history', []) # In a real app, you might serialize this differently
        })
        
    except Exception as e:
        logger.error(f"Error in chat endpoint: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
