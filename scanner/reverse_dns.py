import socket

def reverse_dns(ip: str):
    try:
        return socket.gethostbyaddr(ip)[0]
    except:
        return None