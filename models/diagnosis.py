from datetime import datetime
from bson import ObjectId

class Diagnosis:
    """Diagnosis record model"""
    
    @staticmethod
    def create(data):
        """Create a new diagnosis record"""
        diagnosis = {
            'patient_id': data.get('patient_id'),
            'symptoms': data.get('symptoms', []),
            'symptom_description': data.get('symptom_description', ''),
            'duration': data.get('duration', ''),
            'severity': data.get('severity', 'moderate'),
            'medical_images': data.get('medical_images', []),
            'ai_analysis': data.get('ai_analysis', {}),
            'possible_diagnoses': data.get('possible_diagnoses', []),
            'suggested_medications': data.get('suggested_medications', []),
            'confidence_scores': data.get('confidence_scores', {}),
            'recommended_tests': data.get('recommended_tests', []),
            'recommended_specialists': data.get('recommended_specialists', []),
            'critical_flags': data.get('critical_flags', []),
            'emergency_level': data.get('emergency_level', 'normal'),
            'language': data.get('language', 'en'),
            'created_at': datetime.utcnow()
        }
        return diagnosis
    
    @staticmethod
    def format_response(diagnosis):
        """Format diagnosis for API response"""
        if diagnosis and '_id' in diagnosis:
            diagnosis['id'] = str(diagnosis['_id'])
            del diagnosis['_id']
        if 'patient_id' in diagnosis:
            diagnosis['patient_id'] = str(diagnosis['patient_id'])
        return diagnosis
