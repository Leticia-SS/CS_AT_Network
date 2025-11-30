import requests

def testar_caminhos(host, port):
    caminhos = ["/", "/admin", "/login", "/dashboard", "/config"]
    url_base = f"http://{host}:{port}"
    
    print(f"Testando caminhos em {url_base}:")
    print("-" * 40)
    
    for caminho in caminhos:
        try:
            resposta = requests.get(url_base + caminho, timeout=5)
            print(f"{caminho:12} -> Status: {resposta.status_code}")
        except requests.exceptions.ConnectionError:
            print(f"{caminho:12} -> ERRO: Servidor não responde")
        except Exception as e:
            print(f"{caminho:12} -> ERRO: {e}")

if __name__ == "__main__":
    testar_caminhos("localhost", 8080)


