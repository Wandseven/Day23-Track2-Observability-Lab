import requests
import time
import random

BASE_URL = "http://localhost:8000"

def drift_attack():
    print("Starting 'The Silent Killer' (Data Drift Attack)...")
    print("Goal: Spike prompt_length PSI by sending unusually long inputs.")
    
    # Một prompt cực dài để gây drift
    long_prompt = "AI " * 500 
    
    for i in range(50):
        try:
            resp = requests.post(
                f"{BASE_URL}/predict",
                json={
                    "prompt": long_prompt + str(random.random()),
                    "model": "llama3-mock"
                },
                timeout=5
            )
            if i % 10 == 0:
                print(f"Sent {i} toxic requests... Status: {resp.status_code}")
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(0.1)

    print("✅ Attack finished. Now wait for the drift detection script to run.")

if __name__ == "__main__":
    drift_attack()
