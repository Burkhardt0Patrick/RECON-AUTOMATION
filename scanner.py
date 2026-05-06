import socket
from concurrent.futures import ThreadPoolExecutor
from utils import COMMON_PORTS

OPEN_PORTS = []


def scan_port(target, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)

        result = sock.connect_ex((target, port))

        if result == 0:

            service = COMMON_PORTS.get(port, "UNKNOWN")

            print(f"[OPEN] Porta {port} -> {service}")

            try:
                sock.send(b"HEAD / HTTP/1.1\r\nHost: test\r\n\r\n")

                response = sock.recv(1024)

                if response:
                    print(response.decode(errors="ignore"))

            except:
                pass

        sock.close()

    except:
        pass


def start_scan(target, ports=100):
    print(f"\n[+] Escaneando {target}\n")

    with ThreadPoolExecutor(max_workers=100) as executor:
        for port in range(1, ports + 1):
            executor.submit(scan_port, target, port)

    print("\n[+] Scan finalizado")