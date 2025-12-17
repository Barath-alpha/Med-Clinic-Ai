import sys
import os
import json
import unittest

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.gemini_service import GeminiService

class TestGeminiPrompt(unittest.TestCase):
    def setUp(self):
        self.service = GeminiService()

    def test_prompt_construction(self):
        prompt = self.service._build_diagnosis_prompt(
            symptoms="Headache and fever", 
            medical_history=None, 
            language='en'
        )
        
        # Check for key new elements in the prompt
        self.assertIn("Dr. AI", prompt)
        self.assertIn("Over-the-Counter (OTC)", prompt)
        self.assertIn("suggested_medications", prompt)
        self.assertIn("step-by-step clinical reasoning", prompt)
        
        print("\nPrompt construction test passed!")

    def test_response_parsing(self):
        mock_response = """
        {
            "possible_diagnoses": [
                {
                    "condition": "Common Cold",
                    "confidence": 90,
                    "description": "Viral infection",
                    "severity": "mild"
                }
            ],
            "suggested_medications": [
                {
                    "name": "Paracetamol",
                    "purpose": "Fever reducer",
                    "dosage": "500 mg every 4-6 hours",
                    "duration": "3 days",
                    "warnings": "Do not exceed daily limit"
                }
            ]
        }
        """
        
        analysis = self.service._parse_diagnosis_response(mock_response)
        
        # Check if medications are parsed
        self.assertIn("suggested_medications", analysis)
        self.assertEqual(len(analysis["suggested_medications"]), 1)
        self.assertEqual(analysis["suggested_medications"][0]["name"], "Paracetamol")
        
        print("\nResponse parsing test passed!")

if __name__ == '__main__':
    unittest.main()
