import google.generativeai as genai
from config import Config
import json
import logging
from duckduckgo_search import DDGS
from services.local_medical_knowledge import get_diagnosis_from_local_knowledge

logger = logging.getLogger(__name__)

class GeminiService:
    """Service for Gemini AI integration"""
    
    def __init__(self):
        """Initialize Gemini AI service"""
        genai.configure(api_key=Config.GEMINI_API_KEY)
        
        # Use Gemini 2.0 Flash for better accuracy and performance
        self.model = genai.GenerativeModel('gemini-2.0-flash')
        
        logger.info("Gemini 2.0 Flash service initialized successfully")
    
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
            
            # Configure generation for complete responses
            generation_config = {
                'temperature': 0.7,
                'top_p': 0.95,
                'top_k': 40,
                'max_output_tokens': 8192,  # Allow longer responses for complete analysis
            }
            
            # Generate response
            response = self.model.generate_content(
                prompt,
                generation_config=generation_config
            )
            
            logger.info(f"Received response from Gemini AI")
            logger.debug(f"Raw response text length: {len(response.text)} characters")
            logger.debug(f"Raw response preview: {response.text[:500]}...")
            
            # Parse the response
            analysis = self._parse_diagnosis_response(response.text)
            
            logger.info(f"Parsed analysis with {len(analysis.get('possible_diagnoses', []))} diagnoses")
            
            return analysis
            
        except Exception as e:
            logger.error(f"Error in Gemini analysis: {str(e)}", exc_info=True)
            
            # Check if it's a quota error - use local knowledge
            if '429' in str(e) or 'quota' in str(e).lower() or 'exceeded' in str(e).lower():
                logger.warning("Gemini API quota exceeded - using local medical knowledge base")
                return self._use_local_knowledge(symptoms)
            
            # For other errors, return meaningful fallback data
            return {
                'possible_diagnoses': [{
                    'condition': 'Medical Evaluation Needed',
                    'confidence': 50,
                    'description': f'Unable to analyze symptoms at this time. Please consult a healthcare professional. Error: {str(e)}',
                    'severity': 'moderate'
                }],
                'suggested_medications': [],
                'home_remedies': [],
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
    
    def _use_local_knowledge(self, symptoms):
        """Use local medical knowledge base when API is unavailable"""
        try:
            logger.info(f"Using local medical knowledge for: {symptoms[:100]}")
            
            # Get diagnosis from local knowledge
            local_data = get_diagnosis_from_local_knowledge(symptoms)
            
            # Format it to match expected structure
            return {
                'possible_diagnoses': local_data.get('conditions', []),
                'suggested_medications': local_data.get('medications', []),
                'home_remedies': local_data.get('home_remedies', []),
                'recommended_tests': local_data.get('tests', []),
                'recommended_specialists': local_data.get('specialists', []),
                'critical_flags': local_data.get('critical_flags', []),
                'emergency_level': local_data.get('emergency_level', 'normal'),
                'general_advice': 'This analysis is based on local medical knowledge. For personalized advice, please consult a healthcare professional.',
                'disclaimer': 'This is a preliminary assessment using local medical knowledge and should not replace professional medical advice.',
                'source': 'local_knowledge_base'
            }
        except Exception as e:
            logger.error(f"Error using local knowledge: {str(e)}")
            return {
                'possible_diagnoses': [{
                    'condition': 'Medical Evaluation Needed',
                    'confidence': 50,
                    'description': 'Please consult a healthcare professional.',
                    'severity': 'moderate'
                }],
                'suggested_medications': [],
                'home_remedies': [],
                'recommended_tests': [],
                'recommended_specialists': ['General Physician'],
                'critical_flags': [],
                'emergency_level': 'normal',
                'general_advice': 'Please consult with a healthcare provider.',
                'error': str(e)
            }
    

    
    def _get_web_search_results(self, symptoms):
        """
        Perform comprehensive web search for medical information
        Uses multiple targeted queries to get detailed medical data
        """
        try:
            # Perform multiple targeted searches for comprehensive data
            search_queries = [
                f"{symptoms} symptoms causes diagnosis",
                f"{symptoms} treatment options home remedies",
                f"{symptoms} over the counter medications OTC drugs",
                f"{symptoms} when to see doctor emergency signs"
            ]
            
            all_results = []
            context = "=== COMPREHENSIVE MEDICAL INFORMATION FROM WEB ===\n\n"
            
            for query in search_queries:
                try:
                    results = DDGS().text(query, max_results=3)
                    all_results.extend(results)
                except Exception as e:
                    logger.warning(f"Search query failed: {query} - {e}")
                    continue
            
            # Organize results by category
            if all_results:
                context += "**Relevant Medical Information:**\n"
                for i, result in enumerate(all_results[:10], 1):  # Limit to top 10 results
                    context += f"\n{i}. **{result.get('title', 'Medical Source')}**\n"
                    context += f"   {result.get('body', '')}\n"
                
                logger.info(f"Retrieved {len(all_results)} comprehensive search results for RAG")
            else:
                context = ""
                logger.warning("No web search results retrieved")
            
            return context
            
        except Exception as e:
            logger.error(f"Web search failed: {str(e)}")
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
- **CRITICAL EMERGENCY DETECTION**: 
    - **IMPORTANT**: If the patient mentions ANY of these emergency keywords or conditions, IMMEDIATELY set emergency_level to "critical":
        * "heart attack", "cardiac arrest", "chest pain", "myocardial infarction"
        * "stroke", "brain attack", "CVA", "sudden weakness", "facial drooping"
        * "severe bleeding", "hemorrhage", "uncontrolled bleeding"
        * "difficulty breathing", "can't breathe", "gasping", "choking"
        * "severe allergic reaction", "anaphylaxis", "throat swelling"
        * "unconscious", "unresponsive", "loss of consciousness"
        * "severe head injury", "head trauma"
        * "severe abdominal pain", "acute abdomen"
        * "seizure", "convulsion", "fits"
        * "suicide", "self-harm", "overdose"
    
    - For these emergencies, you MUST:
        1. Set emergency_level to "critical"
        2. Add detailed warning to critical_flags array
        3. Recommend IMMEDIATE emergency medical attention (call 911/ambulance)
        4. Do NOT suggest OTC medications for life-threatening emergencies
    
    - Also flag these specific symptom patterns as emergencies:
        * Chest pain/pressure with arm/jaw pain, shortness of breath, cold sweats → Heart Attack
        * Sudden numbness/weakness (one side), confusion, trouble speaking/seeing → Stroke
        * Difficulty breathing, swelling of face/throat, rapid pulse → Severe Allergic Reaction
        * Bleeding that won't stop after 10 minutes → Severe Bleeding
        * Loss of consciousness, severe headache, vomiting after head injury → Severe Head Injury
        * Severe shortness of breath, gasping, blue lips/face → Respiratory Emergency
        * Sudden severe pain, rigid abdomen, vomiting blood → Abdominal Emergency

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
    "home_remedies": [
        {{
            "remedy": "Name of home remedy or lifestyle change",
            "instructions": "How to apply or implement this remedy",
            "effectiveness": "What this helps with",
            "precautions": "Any warnings or when to avoid"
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
    "general_advice": "Detailed lifestyle, diet, and self-care advice for managing this condition at home. Include rest recommendations, hydration, dietary changes, when to seek medical help, and what to avoid.",
    "disclaimer": "Standard medical disclaimer statement"
}}

**IMPORTANT INSTRUCTIONS FOR GENERAL (NON-EMERGENCY) CONDITIONS**:
- For common conditions like cold, flu, headache, minor pain, allergies:
    1. Provide 2-3 effective home remedies with clear instructions
    2. Suggest appropriate OTC medications with proper dosages
    3. Include lifestyle advice (rest, hydration, diet, activity modifications)
    4. Specify when symptoms should improve and when to see a doctor
    5. List warning signs that would require medical attention

- For moderate conditions that need monitoring:
    1. Set emergency_level to "moderate" or "high" (not critical unless life-threatening)
    2. Provide home care instructions while emphasizing medical consultation
    3. Suggest timeline for seeking professional help

- Only set emergency_level to "critical" for TRUE EMERGENCIES (life-threatening conditions)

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
            
            if 'home_remedies' not in analysis:
                analysis['home_remedies'] = []
            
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
            
            if 'disclaimer' not in analysis:
                analysis['disclaimer'] = 'This is an AI-generated preliminary assessment and should not replace professional medical advice.'
            
            # Log what we successfully parsed
            logger.info(f"Successfully parsed analysis:")
            logger.info(f"  - Diagnoses: {len(analysis.get('possible_diagnoses', []))}")
            logger.info(f"  - Medications: {len(analysis.get('suggested_medications', []))}")
            logger.info(f"  - Home Remedies: {len(analysis.get('home_remedies', []))}")
            logger.info(f"  - Tests: {len(analysis.get('recommended_tests', []))}")
            logger.info(f"  - Specialists: {len(analysis.get('recommended_specialists', []))}")
            logger.info(f"  - Emergency Level: {analysis.get('emergency_level', 'unknown')}")
            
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
    
    def analyze_lab_report(self, image_path, report_type='general'):
        """
        Analyze lab report using Gemini Vision API
        
        Args:
            image_path: Path to the lab report image
            report_type: Type of report (blood_test, urine_test, etc.)
        
        Returns:
            Detailed analysis of the lab report
        """
        try:
            import PIL.Image
            
            # Load the image
            img = PIL.Image.open(image_path)
            
            # Build prompt for lab report analysis
            prompt = f"""You are an expert medical laboratory analyst. Analyze this {report_type} lab report image.

Instructions:
1. **Extract Values**: Identify all test parameters, their values, units, and reference ranges
2. **Flag Abnormalities**: Highlight any values outside normal ranges
3. **Interpret**: Explain what abnormal values might indicate
4. **Recommend**: Suggest follow-up tests or specialist consultations if needed
5.**important**: First check the image wheather it is medical lab report or not. If not tell given is not a lab report .
IMPORTANT: 
- Be precise with numbers and units
- Clearly mark HIGH or LOW values
- Provide context for what abnormalities might mean
- Always recommend consulting a doctor for interpretation
- First check the image wheather it is medical lab report or not. If not tell given is not a lab report .
Response Format (JSON ONLY):
{{
    "test_results": [
        {{
            "parameter": "Test name",
            "value": "Measured value",
            "unit": "Unit of measurement",
            "reference_range": "Normal range",
            "status": "normal/high/low",
            "interpretation": "What this means"
        }}
    ],
    "abnormal_findings": [
        {{
            "parameter": "Test name",
            "value": "Value",
            "concern_level": "mild/moderate/severe",
            "explanation": "Detailed explanation"
        }}
    ],
    "overall_assessment": "Summary of the report",
    "recommendations": ["Recommendation 1", "Recommendation 2"],
    "specialist_referral": ["Specialist type if needed"],
    "disclaimer": "Standard medical disclaimer"
}}

Provide ONLY valid JSON."""
            
            # Generate response using Gemini Vision
            response = self.model.generate_content([prompt, img])
            
            logger.info(f"Received lab report analysis from Gemini")
            
            # Parse response
            analysis = self._parse_lab_report_response(response.text)
            
            return analysis
            
        except Exception as e:
            logger.error(f"Error analyzing lab report: {str(e)}")
            return {
                'test_results': [],
                'abnormal_findings': [],
                'overall_assessment': 'Unable to analyze report. Please consult with a healthcare professional.',
                'recommendations': ['Upload a clearer image', 'Consult with your doctor'],
                'specialist_referral': [],
                'error': str(e)
            }
    
    def _parse_lab_report_response(self, response_text):
        """Parse Gemini lab report response into structured format"""
        try:
            # Remove markdown code blocks if present
            response_text = response_text.strip()
            
            if '```json' in response_text:
                start = response_text.find('```json') + 7
                end = response_text.find('```', start)
                response_text = response_text[start:end].strip()
            elif response_text.startswith('```'):
                lines = response_text.split('\n')
                response_text = '\n'.join(lines[1:-1]).strip()
            
            # Parse JSON
            analysis = json.loads(response_text)
            
            # Ensure required fields
            if 'test_results' not in analysis:
                analysis['test_results'] = []
            if 'abnormal_findings' not in analysis:
                analysis['abnormal_findings'] = []
            if 'overall_assessment' not in analysis:
                analysis['overall_assessment'] = 'Lab report analyzed. Please consult with your doctor for interpretation.'
            if 'recommendations' not in analysis:
                analysis['recommendations'] = ['Consult with your healthcare provider']
            if 'specialist_referral' not in analysis:
                analysis['specialist_referral'] = []
            
            return analysis
            
        except json.JSONDecodeError as e:
            logger.error(f"Failed to parse lab report JSON: {str(e)}")
            return {
                'test_results': [],
                'abnormal_findings': [],
                'overall_assessment': 'Unable to parse report. Please ensure the image is clear and try again.',
                'recommendations': ['Upload a clearer image', 'Consult with your doctor'],
                'specialist_referral': [],
                'parse_error': str(e),
                'raw_response': response_text[:500]
            }

