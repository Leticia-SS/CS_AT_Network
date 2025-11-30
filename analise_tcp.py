from scapy.all import *

def contar_pacotes_tcp(pcap_file):
    pacotes = rdpcap(pcap_file)
    contador_tcp = 0
    
    for pacote in pacotes:
        if pacote.haslayer(TCP):
            contador_tcp += 1
    
    print(f"Total de pacotes: {len(pacotes)}")
    print(f"Pacotes TCP: {contador_tcp}")
    print(f"Percentual TCP: {(contador_tcp/len(pacotes))*100:.2f}%")
    
    return contador_tcp

if __name__ == "__main__":
    arquivo = "captura.pcap"
    contar_pacotes_tcp(arquivo)



