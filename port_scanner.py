import socket

target = input("Digite o IP ou host: ")
ports = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445, 3389]

print(f"\nEscaneando {target}...\n")

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    result = s.connect_ex((target, port))
    
    if result == 0:
        print(f"[ABERTA] Porta {port}")
    
    s.close()

print("\nScan finalizado.")