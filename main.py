from scanner import start_scan
import socket


def resolve_target(target):
    try:
        ip = socket.gethostbyname(target)
        return ip
    except:
        print("Erro ao resolver domínio")
        return None


def main():
    target = input("Alvo: ")

    ip = resolve_target(target)

    if ip:
        print(f"IP encontrado: {ip}")
        start_scan(ip, 1000)


if __name__ == "__main__":
    main()