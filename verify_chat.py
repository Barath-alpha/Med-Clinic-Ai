import requests
import json
import time

def verify_chat():
    url = "http://localhost:5000/api/chat/send"
    payload = {
        "message": "Hello, are you a doctor?"
    }
    
    print(f"Sending request to {url}...")
    try:
        response = requests.post(url, json=payload, headers={'Content-Type': 'application/json'})
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print("Response JSON:")
            print(json.dumps(data, indent=2))
            
            if data.get('success') and data.get('response'):
                print("\nSUCCESS: Chat backend is working!")
                return True
            else:
                print("\nFAILURE: Response missing success or content.")
                return False
        else:
            print(f"\nFAILURE: Server returned {response.text}")
            return False
            
    except Exception as e:
        print(f"\nERROR: Could not connect to server. {str(e)}")
        return False

if __name__ == "__main__":
    # Wait a bit to ensure server is fully ready
    time.sleep(2)
    verify_chat()
