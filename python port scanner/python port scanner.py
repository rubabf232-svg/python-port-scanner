import socket
import threading
from queue import Queue

print("=" * 50)
print("        Python Network Port Scanner")
print("=" * 50)

target = input("Enter Target IP (Example: 127.0.0.1): ").strip()

try:
    socket.inet_aton(target)
except OSError:
    print("Invalid IP Address.")
    exit()

start_port = int(input("Start Port: "))
end_port = int(input("End Port: "))

queue = Queue()

def scan_port():
    while not queue.empty():
        port = queue.get()

        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1)

            result = s.connect_ex((target, port))

            if result == 0:
                print(f"[OPEN ] Port {port}")

            s.close()

        except Exception:
            pass

        queue.task_done()

for port in range(start_port, end_port + 1):
    queue.put(port)

threads = []

for _ in range(100):
    t = threading.Thread(target=scan_port)
    t.daemon = True
    t.start()
    threads.append(t)

queue.join()

print("\nScan Completed.")