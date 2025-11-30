import socket

HOST = '0.0.0.0'
PORT = 5001

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen()
    print(f"Servidor escutando em {HOST}:{PORT}")
    
    conn, addr = s.accept()
    with conn:
        print(f"Cliente conectado: {addr}")
        
        data = conn.recv(1024)
        print(f"Mensagem recebida: {data.decode()}")
        
        conn.sendall(data)
        print("Eco enviado para o cliente")


