import socket
import time
from concurrent.futures import ThreadPoolExecutor
import threading

print_lock = threading.Lock()
open_ports = []


def resolve_target(target: str) -> str:
    try:
        return socket.gethostbyname(target)
    except socket.gaierror:
        raise ValueError(f"Hata: '{target}' alan adi veya IP adresi cozumlenemedi.")


def get_service_name(port: int) -> str:
    try:
        return socket.getservbyport(port, "tcp").upper()
    except OSError:
        return "Bilinmeyen Servis"


def scan_port(target_ip: str, port: int, timeout: float = 1.0) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.settimeout(timeout)
        result = sock.connect_ex((target_ip, port))
        if result == 0:
            service = get_service_name(port)
            with print_lock:
                open_ports.append((port, service))
                print(f"[+] Port {port:<5} | Durum: ACIK | Servis: {service}")


def parse_port_range(port_range_str: str) -> tuple[int, int]:
    try:
        start_str, end_str = port_range_str.strip().split("-")
        start_port, end_port = int(start_str), int(end_str)
        if not (1 <= start_port <= 65535 and 1 <= end_port <= 65535 and start_port <= end_port):
            raise ValueError
        return start_port, end_port
    except ValueError:
        raise ValueError("Hata: Port araligi '1-1024' formatinda ve 1-65535 sinirlari icinde olmalidir.")


def main():
    print("=== Cok Is Parcacikli TCP Port Tarayici ===")
    target = input("Hedef adres (orn. scanme.nmap.org): ").strip()
    port_range_input = input("Port araligi (orn. 1-1024): ").strip()

    try:
        target_ip = resolve_target(target)
        start_port, end_port = parse_port_range(port_range_input)
    except ValueError as err:
        print(err)
        return

    max_threads = 75
    ports = range(start_port, end_port + 1)

    print(f"\n[*] Hedef: {target} ({target_ip})")
    print(f"[*] Taranan Aralik: {start_port}-{end_port} | Thread Sayisi: {max_threads}")
    print("-" * 55)

    start_time = time.time()

    with ThreadPoolExecutor(max_workers=max_threads) as executor:
        for port in ports:
            executor.submit(scan_port, target_ip, port)

    elapsed_time = time.time() - start_time

    print("-" * 55)
    print(f"[*] Tarama tamamlandi. Toplam {len(open_ports)} acik port bulundu.")
    print(f"[*] Gecen Sure: {elapsed_time:.2f} saniye")


if __name__ == "__main__":
    main()
