import socket

def scan(host, port, timeout=2.0):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        if s.connect_ex((host, port)) != 0:
            return None

        try:
            banner = s.recv(1024)

            if not banner:
                s.send(b"HEAD / HTTP/1.0\r\n\r\n")
                banner = s.recv(1024)

            return banner.decode("utf-8", errors="replace").strip()
        except socket.timeout:
            return "(no banner)"

host  = input("Host: ").strip()
ports = [21, 22, 25, 80, 443, 3306, 8080]

print(f"\n{'PORT':<8} {'BANNER'}")
print("-" * 60)

for port in ports:
    result = scan(host, port)
    if result is not None:
        print(f"{port:<8} {result[:50]}")