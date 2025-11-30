import socket

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 6000
MESSAGE = "teste UDP"

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
    s.sendto(MESSAGE.encode(), (SERVER_HOST, SERVER_PORT))
    print(f"Mensagem '{MESSAGE}' enviada para {SERVER_HOST}:{SERVER_PORT}")



