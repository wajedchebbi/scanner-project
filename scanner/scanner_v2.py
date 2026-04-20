import socket

def is_open(host, port, timeout=0.5):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((host, port)) == 0

host  = input("Host: ").strip()
start = int(input("Start port: ").strip())
end   = int(input("End port:   ").strip())

print(f"\nScanning {host} ports {start}–{end}...\n")

for port in range(start, end + 1):
    if is_open(host, port):
        print(f"[+] Port {port} OPEN")