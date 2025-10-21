import requests
import threading
import time

# Target your own local server
target = "http://192.168.100.113:3000"

# Adjustable settings
REQUESTS_PER_THREAD = 500     # Requests each thread sends
NUM_THREADS = 20              # How many threads to run
DELAY_BETWEEN_REQUESTS = 0.01 # Seconds; decrease to hit faster, increase to protect your system

def spam_reload():
    for _ in range(REQUESTS_PER_THREAD):
        try:
            response = requests.get(target)
            print(f"{response.status_code} OK")
        except Exception as e:
            print(f"Error: {e}")
        time.sleep(DELAY_BETWEEN_REQUESTS)

# Launching multiple threads
threads = []
for _ in range(NUM_THREADS):
    t = threading.Thread(target=spam_reload)
    t.start()
    threads.append(t)

# Wait for all threads to finish
for t in threads:
    t.join()

print("Finished spamming.")
