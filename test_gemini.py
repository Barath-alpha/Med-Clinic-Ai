"""
Test script to verify Gemini API connectivity and functionality
"""
import google.generativeai as genai
from config import Config
import sys

def test_gemini_api():
    """Test if Gemini API is working"""
    
    print("=" * 60)
    print("GEMINI API TEST")
    print("=" * 60)
    
    # Check if API key is configured
    if not Config.GEMINI_API_KEY:
        print("❌ ERROR: GEMINI_API_KEY not found in environment variables")
        print("Please check your .env file")
        return False
    
    print(f"✓ API Key found: {Config.GEMINI_API_KEY[:10]}...{Config.GEMINI_API_KEY[-4:]}")
    print(f"✓ Model: {Config.GEMINI_MODEL}")
    
    try:
        # Configure Gemini
        genai.configure(api_key=Config.GEMINI_API_KEY)
        print("✓ Gemini configured successfully")
        
        # Initialize model
        model = genai.GenerativeModel('gemini-2.0-flash')
        print("✓ Model initialized successfully")
        
        # Test simple prompt
        print("\nTesting API with simple prompt...")
        response = model.generate_content("Say 'Hello, MedClinic AI is working!' in one sentence.")
        
        print("\n" + "=" * 60)
        print("API RESPONSE:")
        print("=" * 60)
        print(response.text)
        print("=" * 60)
        
        print("\n✅ SUCCESS: Gemini API is working correctly!")
        return True
        
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        
        # Check for specific error types
        if '429' in str(e):
            print("\n⚠️  QUOTA EXCEEDED: You've hit the API rate limit")
            print("   - Wait a few minutes and try again")
            print("   - Or upgrade your API plan")
        elif '401' in str(e) or 'authentication' in str(e).lower():
            print("\n⚠️  AUTHENTICATION ERROR: Invalid API key")
            print("   - Check your GEMINI_API_KEY in .env file")
            print("   - Verify the key is active in Google AI Studio")
        elif '403' in str(e):
            print("\n⚠️  PERMISSION ERROR: API key doesn't have required permissions")
        else:
            print("\n⚠️  UNKNOWN ERROR: Check your internet connection and API key")
        
        return False

if __name__ == "__main__":
    success = test_gemini_api()
    sys.exit(0 if success else 1)
