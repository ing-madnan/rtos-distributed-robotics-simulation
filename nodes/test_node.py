import socket
import time

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

addr = ("127.0.0.1", 5000)

while True:
    sock.sendto(b"hello", addr)
    print("[NODE] sent hello")
    time.sleep(1)