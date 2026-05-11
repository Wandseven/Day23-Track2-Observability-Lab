import requests
import time

BASE_URL = "http://localhost:8000"

def error_storm():
    print("Starting 'The Dependency Failure' (Error Storm)...")
    print("Goal: Trigger ServiceDown and HighErrorRate alerts.")
    
    for i in range(100):
        try:
            # Ép API trả về lỗi 503 bằng flag fail=True
            resp = requests.post(
                f"{BASE_URL}/predict",
                json={
                    "prompt": "Test failure",
                    "model": "llama3-mock",
                    "fail": True
                },
                timeout=5
            )
            if i % 20 == 0:
                print(f"Sent {i} failure requests... Status: {resp.status_code}")
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(0.05)

    print("✅ Attack finished. Check Alertmanager and Slack!")

if __name__ == "__main__":
    error_storm()
