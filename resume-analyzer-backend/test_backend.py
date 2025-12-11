"""
Simple script to test the backend API
Run this after starting the server: uvicorn app.main:app --reload --port 8000
"""

import requests
import json

BASE_URL = "http://localhost:8000"

def test_root():
    """Test the root endpoint"""
    print("=" * 50)
    print("Testing root endpoint...")
    print("=" * 50)
    try:
        response = requests.get(f"{BASE_URL}/")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        print("✅ Root endpoint working!\n")
        return True
    except Exception as e:
        print(f"❌ Error: {e}\n")
        return False

def test_analyze(file_path):
    """Test the analyze-bulk endpoint"""
    print("=" * 50)
    print(f"Testing analyze-bulk endpoint with file: {file_path}")
    print("=" * 50)
    try:
        with open(file_path, "rb") as f:
            files = {"files": f}
            response = requests.post(f"{BASE_URL}/analyze-bulk", files=files)
            print(f"Status Code: {response.status_code}")
            if response.status_code == 200:
                result = response.json()
                print(f"\n✅ Analysis successful!")
                print(f"\nResults:")
                print(json.dumps(result, indent=2))
                return True
            else:
                print(f"❌ Error: {response.text}")
                return False
    except FileNotFoundError:
        print(f"❌ File not found: {file_path}")
        print("Create a test resume file first!")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("\n🧪 Backend API Test Script\n")
    
    # Test root endpoint
    if not test_root():
        print("❌ Backend server might not be running!")
        print("Start it with: uvicorn app.main:app --reload --port 8000")
        exit(1)
    
    # Test analyze endpoint
    test_file = "test-resume.txt"
    test_analyze(test_file)
    
    print("\n" + "=" * 50)
    print("Test complete!")
    print("=" * 50)

