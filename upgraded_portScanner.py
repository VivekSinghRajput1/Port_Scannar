import socket   # for network commection
import threading #for faster scanning {multithreading}

target = input("Enter the IP address to scan:")

def scan_port(port):
    s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)
    s.settimeout(0.5)
    result = s.connect_ex((target, port))
    if result == 0:
        print(f"Port {port} is open")
    s.close()

for port in range(1, 1025):
    thread = threading.Thread(target = scan_port, args = (port,))
    thread.start()