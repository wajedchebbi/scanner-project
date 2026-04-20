import socket

def grab_banner(host, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(2.0)
            if s.connect_ex((host, port)) != 0:
                return None

            banner = s.recv(1024)

            if not banner:
                s.send(b"HEAD / HTTP/1.0\r\n\r\n")
                banner = s.recv(1024)

            if banner:
                return banner.decode("utf-8", errors="replace").strip()
            return None
    except:
        return None