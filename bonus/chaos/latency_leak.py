import requests
import threading
import time

BASE_URL = "http://localhost:8000"

def send_request():
    try:
        requests.post(
            f"{BASE_URL}/predict",
            json={"prompt": "Slow down test " * 10, "model": "llama3-mock"},
            timeout=10
        )
    except:
        pass

def latency_leak():
    print("Starting 'The Slow Death' (Latency Leak)...")
    print("Goal: Saturate the app workers to increase response time.")
    
    threads = []
    for _ in range(200):  # Bắn 200 requests cùng lúc
        t = threading.Thread(target=send_request)
        t.start()
        threads.append(t)
    
    for t in threads:
        t.join()
        
    print("✅ Attack finished. Check the Latency panel in Grafana!")

if __name__ == "__main__":
    latency_leak()
