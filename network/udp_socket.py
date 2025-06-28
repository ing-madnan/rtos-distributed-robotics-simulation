import socket

class UDPSocket:
    def __init__(self, host="127.0.0.1", port=0):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind((host, port))

    def send(self, message: bytes, addr):
        self.sock.sendto(message, addr)

    def receive(self, buffer=4096):
        return self.sock.recvfrom(buffer)