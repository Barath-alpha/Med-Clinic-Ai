import sys
import os
sys.path.append(os.getcwd())
from services.gemini_service import GeminiService
import logging

# Configure logging to see the output
logging.basicConfig(level=logging.INFO)

def test_rag():
    service = GeminiService()
    symptoms = "bad headache and fever"
    
    print(f"Testing RAG with symptoms: {symptoms}")
    
    # 1. Test Search Directly
    print("\n--- Testing Search Method ---")
    search_results = service._get_web_search_results(symptoms)
    if search_results:
        print("Search Results Found:")
        print(search_results[:500] + "...")
    else:
        print("No search results found.")

    # 2. Test Prompt Building (mocking the search result if it failed or just using it)
    print("\n--- Testing Prompt Construction ---")
    prompt = service._build_diagnosis_prompt(symptoms, None, 'en', search_context=search_results)
    
    if "Relevant Web Search Information" in prompt:
        print("SUCCESS: RAG context successfully injected into prompt.")
    else:
        print("FAILURE: RAG context NOT found in prompt.")
        
    if "ONLY suggest Over-the-Counter (OTC) medications" in prompt:
         print("SUCCESS: OTC instruction found in prompt.")
    else:
         print("FAILURE: OTC instruction NOT found in prompt.")

if __name__ == "__main__":
    test_rag()
