"""
Test script to verify Gemini 2.0 Flash analysis completeness
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.gemini_service import GeminiService
import json

def test_analysis():
    print("Testing Gemini 2.0 Flash Analysis...")
    print("=" * 60)
    
    service = GeminiService()
    
    # Test with a simple symptom
    symptoms = "headache and fever"
    print(f"\nTest Symptom: {symptoms}")
    print("-" * 60)
    
    try:
        result = service.analyze_symptoms(symptoms)
        
        print("\n✓ Analysis completed successfully!")
        print(f"\nResults Summary:")
        print(f"  - Diagnoses: {len(result.get('possible_diagnoses', []))}")
        print(f"  - Medications: {len(result.get('suggested_medications', []))}")
        print(f"  - Home Remedies: {len(result.get('home_remedies', []))}")
        print(f"  - Tests: {len(result.get('recommended_tests', []))}")
        print(f"  - Specialists: {len(result.get('recommended_specialists', []))}")
        print(f"  - Emergency Level: {result.get('emergency_level', 'N/A')}")
        
        print(f"\n\nFull Response:")
        print(json.dumps(result, indent=2))
        
        # Check completeness
        if len(result.get('possible_diagnoses', [])) == 0:
            print("\n⚠️  WARNING: No diagnoses returned!")
        if len(result.get('suggested_medications', [])) == 0:
            print("\n⚠️  WARNING: No medications returned!")
        if len(result.get('home_remedies', [])) == 0:
            print("\n⚠️  WARNING: No home remedies returned!")
            
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_analysis()
