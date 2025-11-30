import socket

HOST = 'localhost'
PORT = 8080

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Servidor HTTP escutando em http://{HOST}:{PORT}")
    
    while True:
        conn, addr = s.accept()
        with conn:
            print(f"Conexão recebida de {addr}")
            
            data = conn.recv(1024)
            
            response = "HTTP/1.1 200 OK\r\n"
            response += "Content-Type: text/plain\r\n"
            response += "Connection: close\r\n"
            response += "\r\n"
            response += "Servidor OK"
            
            conn.sendall(response.encode())
            print("Resposta enviada: HTTP/1.1 200 OK")


