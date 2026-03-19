from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
from services.gemini_service import GeminiService
import os
import logging

logger = logging.getLogger(__name__)

medicine_bp = Blueprint('medicine', __name__)
gemini_service = GeminiService()

@medicine_bp.route('/analyze', methods=['POST'])
def analyze_medicine():
    """Analyze medicine image"""
    try:
        if 'image' not in request.files:
            return jsonify({
                'success': False,
                'error': 'No image file provided'
            }), 400
        
        file = request.files['image']
        
        if file.filename == '':
            return jsonify({
                'success': False,
                'error': 'No file selected'
            }), 400
            
        # Create upload directory if it doesn't exist
        upload_dir = 'static/uploads/medicine'
        os.makedirs(upload_dir, exist_ok=True)
        
        # Save file
        filename = secure_filename(file.filename)
        filepath = os.path.join(upload_dir, filename)
        file.save(filepath)
        
        # Analyze medicine
        analysis = gemini_service.analyze_medicine(filepath)
        
        if analysis.get('identified', False) or 'error' in analysis:
             # Clean up file after analysis (optional, keeping it for now for debugging)
             # os.remove(filepath)
             pass
        
        return jsonify({
            'success': True,
            'analysis': analysis
        })
        
    except Exception as e:
        logger.error(f"Error analyzing medicine: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
