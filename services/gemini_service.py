import google.generativeai as genai
from config import Config
import json
import logging
from services.demo_diagnosis_service import DemoDiagnosisService
from duckduckgo_search import DDGS

logger = logging.getLogger(__name__)

class GeminiService:
    """Service for Gemini AI integration"""
    
    def __init__(self):
        self.demo_service = DemoDiagnosisService()
        genai.configure(api_key=Config.GEMINI_API_KEY)
        self.model = genai.GenerativeModel(Config.GEMINI_MODEL)
    
    def analyze_symptoms(self, symptoms, medical_history=None, language='en'):
        """
        Analyze patient symptoms and provide diagnosis suggestions
        
        Args:
            symptoms: List of symptoms or symptom description
            medical_history: Patient's medical history
            language: Language code for response
        
        Returns:
            Dictionary with diagnosis analysis
        """
        try:
            # Perform RAG: Get web search results
            search_context = self._get_web_search_results(symptoms)
            
            # Build the prompt
            prompt = self._build_diagnosis_prompt(symptoms, medical_history, language, search_context)
            
            logger.info(f"Sending prompt to Gemini AI for symptoms: {symptoms[:100]}...")
            
            # Generate response
            response = self.model.generate_content(prompt)
            
            logger.info(f"Received response from Gemini AI")
            logger.debug(f"Raw response text: {response.text[:500]}...")
            
            # Parse the response
            analysis = self._parse_diagnosis_response(response.text)
            
            logger.info(f"Parsed analysis with {len(analysis.get('possible_diagnoses', []))} diagnoses")
            
            return analysis
            
        except Exception as e:
            logger.error(f"Error in Gemini analysis: {str(e)}", exc_info=True)
            
            # Check if it's a quota error
            if '429' in str(e) or 'quota' in str(e).lower():
                logger.warning("Gemini API quota exceeded, using demo diagnosis service")
                return self.demo_service.analyze_symptoms(symptoms)
            
            # For other errors, return meaningful fallback data
            return {
                'possible_diagnoses': [{
                    'condition': 'Medical Evaluation Needed',
                    'confidence': 50,
                    'description': f'Unable to analyze symptoms at this time. Please consult a healthcare professional.',
                    'severity': 'moderate'
                }],
                'recommended_tests': [{
                    'test': 'General Physical Examination',
                    'reason': 'To properly assess your symptoms',
                    'urgency': 'routine'
                }],
                'recommended_specialists': ['General Physician'],
                'critical_flags': [],
                'emergency_level': 'normal',
                'general_advice': 'Please schedule an appointment with a healthcare provider to discuss your symptoms.',
                'error': str(e)
            }
    

    
    def _get_web_search_results(self, symptoms):
        """Get relevant medical info from web search"""
        try:
            query = f"medical symptoms diagnosis treatment {symptoms} over the counter medication"
            results = DDGS().text(query, max_results=3)
            
            context = "Relevant Web Search Information:\n"
            for r in results:
                context += f"- {r['title']}: {r['body']}\n"
            
            logger.info(f"Retrieved {len(results)} search results for RAG")
            return context
        except Exception as e:
            logger.warning(f"Web search failed: {e}")
            return ""

    def _build_diagnosis_prompt(self, symptoms, medical_history, language, search_context=""):
        """Build the prompt for Gemini AI"""
        
        language_map = {
            'en': 'English',
            'hi': 'Hindi',
            'ta': 'Tamil',
            'te': 'Telugu',
            'es': 'Spanish'
        }
        
        lang_name = language_map.get(language, 'English')
        
        prompt = f"""You are an experienced and empathetic medical diagnostician (Dr. AI). 
Your goal is to analyze patient symptoms and provide a preliminary medical assessment using step-by-step clinical reasoning.

Patient Symptoms:
{symptoms}
"""
        

        
        if medical_history:
            prompt += f"\nMedical History:\n{json.dumps(medical_history, indent=2)}\n"
            
        if search_context:
            prompt += f"\n{search_context}\n"
        
        prompt += f"""
Instructions:
1. **Analyze**: Carefully review the symptoms and medical history. Consider common and rare conditions.
2. **Reason**: Think step-by-step about what could be causing these symptoms. Rule out unlikely causes.
3. **Assess**: Identify the most likely diagnoses and potential critical emergency signs.
4. **Suggest**: Recommend appropriate tests and *Over-the-Counter (OTC)* medications if applicable.
5. **Output**:  Provide your final assessment in the specified JSON format.

IMPORTANT SAFETY & ETHICAL GUIDELINES:
- This is for informational purposes only. ALWAYS emphasize this is not a substitute for professional medical advice.
- Suggested Medications: 
    - ONLY suggest Over-the-Counter (OTC) medications (e.g., Ibuprofen, Acetaminophen, Antihistamines). 
    - DO NOT suggest prescription-only medications (e.g., Antibiotics, Steroids) unless you explicitly state "Consult a doctor for prescription".
    - Explain WHY each medication is suggested.
    - Include clear dosage instructions, duration, and warnings (e.g., "Consult a doctor if symptoms persist").
- Critical Flags: Immediately flag any symptoms indicating a life-threatening emergency (e.g., heart attack, stroke).

Response Format (JSON ONLY):
{{
    "possible_diagnoses": [
        {{
            "condition": "Name of the condition",
            "confidence": 85,
            "description": "Clear explanation of why this diagnosis is likely based on symptoms.",
            "severity": "mild/moderate/severe"
        }}
    ],
    "suggested_medications": [
        {{
            "name": "Generic Name (Brand Name example)",
            "purpose": "What symptom this treats",
            "dosage": "General dosage guideline (e.g., 1 tablet every 4-6 hours)",
            "duration": "Max duration before seeking help",
            "warnings": "Side effects or contraindications (e.g., do not take if pregnant)"
        }}
    ],
    "recommended_tests": [
        {{
            "test": "Name of the test",
            "reason": "Why this test is needed",
            "urgency": "routine/urgent/emergency"
        }}
    ],
    "recommended_specialists": ["Specialist Name"],
    "critical_flags": ["Detailed warning if any red flags found"],
    "emergency_level": "normal/moderate/high/critical",
    "general_advice": "Lifestyle or home care advice",
    "disclaimer": "Standard medical disclaimer statement"
}}

Respond in {lang_name}. Provide ONLY the valid JSON.
"""
        return prompt
    
    def _parse_diagnosis_response(self, response_text):
        """Parse Gemini response into structured format"""
        try:
            # Try to extract JSON from response
            response_text = response_text.strip()
            
            # Remove markdown code blocks if present
            if '```json' in response_text:
                # Extract content between ```json and ```
                start = response_text.find('```json') + 7
                end = response_text.find('```', start)
                response_text = response_text[start:end].strip()
            elif response_text.startswith('```'):
                # Handle generic code blocks
                lines = response_text.split('\n')
                response_text = '\n'.join(lines[1:-1]).strip()
            
            # Parse JSON
            analysis = json.loads(response_text)
            
            # Ensure all required fields exist with defaults
            if 'possible_diagnoses' not in analysis or not analysis['possible_diagnoses']:
                analysis['possible_diagnoses'] = [{
                    'condition': 'General Health Concern',
                    'confidence': 60,
                    'description': 'Based on the symptoms provided, further medical evaluation is recommended.',
                    'severity': 'moderate'
                }]
            
            if 'suggested_medications' not in analysis:
                analysis['suggested_medications'] = []
            
            if 'recommended_tests' not in analysis or not analysis['recommended_tests']:
                analysis['recommended_tests'] = [{
                    'test': 'General Physical Examination',
                    'reason': 'To assess overall health and identify any underlying conditions',
                    'urgency': 'routine'
                }]
            
            if 'recommended_specialists' not in analysis or not analysis['recommended_specialists']:
                analysis['recommended_specialists'] = ['General Physician']
            
            if 'critical_flags' not in analysis:
                analysis['critical_flags'] = []
            
            if 'emergency_level' not in analysis:
                analysis['emergency_level'] = 'normal'
            
            if 'general_advice' not in analysis:
                analysis['general_advice'] = 'Please consult with a healthcare professional for proper diagnosis and treatment.'
            
            return analysis
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse JSON response: {str(e)}")
            logger.error(f"Response text: {response_text}")
            
            # Return meaningful fallback data instead of empty arrays
            return {
                'possible_diagnoses': [{
                    'condition': 'Medical Evaluation Needed',
                    'confidence': 50,
                    'description': 'Unable to provide specific diagnosis. Please consult a healthcare professional for proper evaluation.',
                    'severity': 'moderate'
                }],
                'recommended_tests': [{
                    'test': 'Comprehensive Health Check',
                    'reason': 'To properly assess your symptoms and overall health',
                    'urgency': 'routine'
                }],
                'recommended_specialists': ['General Physician', 'Family Medicine'],
                'critical_flags': [],
                'emergency_level': 'normal',
                'general_advice': 'Please schedule an appointment with a healthcare provider to discuss your symptoms.',
                'raw_response': response_text[:500],  # Include first 500 chars for debugging
                'parse_error': str(e)
            }
    
    def analyze_medical_image(self, image_path, image_type, symptoms=None):
        """
        Analyze medical images (X-ray, CT scan)
        
        Args:
            image_path: Path to the image file
            image_type: Type of image (xray, ct_scan, etc.)
            symptoms: Related symptoms
        
        Returns:
            Analysis of the medical image
        """
        try:
            # For now, return a placeholder
            # In production, you would use Gemini's vision capabilities
            return {
                'image_type': image_type,
                'analysis': 'Image uploaded successfully. Professional radiologist review recommended.',
                'findings': [],
                'recommendations': ['Consult with a radiologist for detailed analysis']
            }
        except Exception as e:
            logger.error(f"Error analyzing medical image: {str(e)}")
            return {
                'error': str(e),
                'analysis': 'Failed to analyze image'
            }
