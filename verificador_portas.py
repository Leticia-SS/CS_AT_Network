import socket

def verificar_porta(host, porta):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(2)
            resultado = s.connect_ex((host, porta))
            return "OPEN" if resultado == 0 else "CLOSED"
    except Exception as e:
        return f"ERRO: {e}"

def main():
    host = "localhost"
    portas = [22, 80, 443]
    
    print(f"Verificando portas em {host}:")
    print("-" * 30)
    
    for porta in portas:
        status = verificar_porta(host, porta)
        print(f"Porta {porta}: {status}")

if __name__ == "__main__":
    main()


