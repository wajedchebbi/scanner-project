import socket

def is_open(host, port, timeout=1.0):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((host, port)) == 0

host = input("Host: ").strip()
port = int(input("Port: ").strip())

if is_open(host, port):
    print(f"[+] Port {port} is OPEN")
else:
    print(f"[-] Port {port} is CLOSED")