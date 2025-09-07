#!/user/bin/env python3

import sys
import socket
import threading
import time

usage = "python3 port_scanner.py TARGET_IP START_PORT END_PORT"

print("_"*70)
print("PORT SCANNER")
print("_"*70)

start_time = time.time()
if(len(sys.argv) != 4):
    print(usage)
    sys.exit()

try:
    target = socket.gethostbyname(sys.argv[1])
except socket.gaierror:
    print("Invalid hostname")
    sys.exit()
start_port = int(sys.argv[2])
end_port = int(sys.argv[3])

print(f"Scanning target {target}")

def scan_port(port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(2)
    conn = sock.connect_ex((target, port))
    if(conn == 0):
        print(f"Port {port} is open")
    sock.close()
for port in range(start_port, end_port + 1):
    thread = threading.Thread(target=scan_port, args=(port,))
    thread.start()
    time.sleep(0.1)
    
    
end_time = time.time()
print(f"Scanning completed in {end_time - start_time} seconds")