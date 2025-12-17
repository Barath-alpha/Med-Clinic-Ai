from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
from database import get_database
from services.gemini_service import GeminiService
import os
import logging
from datetime import datetime

logger = logging.getLogger(__name__)
lab_report_bp = Blueprint('lab_report', __name__)
gemini_service = GeminiService()

@lab_report_bp.route('/analyze', methods=['POST'])
def analyze_lab_report():
    """Analyze uploaded lab report using Gemini Vision"""
    try:
        if 'report' not in request.files:
            return jsonify({
                'success': False,
                'error': 'No report file provided'
            }), 400
        
        file = request.files['report']
        patient_id = request.form.get('patient_id')
        report_type = request.form.get('report_type', 'general')
        
        if file.filename == '':
            return jsonify({
                'success': False,
                'error': 'No file selected'
            }), 400
        
        # Create upload directory
        upload_dir = 'static/uploads/lab_reports'
        os.makedirs(upload_dir, exist_ok=True)
        
        # Save file
        filename = secure_filename(file.filename)
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{timestamp}_{filename}"
        filepath = os.path.join(upload_dir, filename)
        file.save(filepath)
        
        logger.info(f"Analyzing lab report: {filepath}")
        
        # Analyze with Gemini Vision
        analysis = gemini_service.analyze_lab_report(filepath, report_type)
        
        # Save to database
        db = get_database()
        report_data = {
            'patient_id': patient_id,
            'report_type': report_type,
            'file_path': filepath,
            'file_name': filename,
            'analysis': analysis,
            'created_at': datetime.utcnow()
        }
        
        result = db.lab_reports.insert_one(report_data)
        
        return jsonify({
            'success': True,
            'message': 'Lab report analyzed successfully',
            'report_id': str(result.inserted_id),
            'analysis': analysis
        }), 200
        
    except Exception as e:
        logger.error(f"Error analyzing lab report: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@lab_report_bp.route('/history/<patient_id>', methods=['GET'])
def get_lab_report_history(patient_id):
    """Get lab report history for a patient"""
    try:
        db = get_database()
        reports = list(db.lab_reports.find({'patient_id': patient_id}).sort('created_at', -1))
        
        for report in reports:
            report['_id'] = str(report['_id'])
            report['created_at'] = report['created_at'].isoformat()
        
        return jsonify({
            'success': True,
            'reports': reports
        }), 200
        
    except Exception as e:
        logger.error(f"Error fetching lab report history: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500
