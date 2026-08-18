import requests
import socket
from concurrent.futures import ThreadPoolExecutor
from colorama import Fore, init
from time import sleep
import os

# Initialize colors
init(autoreset=True)

# Clear terminal
os.system("cls" if os.name == "nt" else "clear")

# TURO Logo
logo = Fore.RED + r"""

████████╗██╗   ██╗██████╗  ██████╗
╚══██╔══╝██║   ██║██╔══██╗██╔═══██╗
   ██║   ██║   ██║██████╔╝██║   ██║
   ██║   ██║   ██║██╔══██╗██║   ██║
   ██║   ╚██████╔╝██║  ██║╚██████╔╝
   ╚═╝    ╚═════╝ ╚═╝  ╚═╝ ╚═════╝

""" + Fore.CYAN + """
        >>> MADE BY TURO <<<
"""

# Animated intro
for char in logo:
    print(char, end="", flush=True)
    sleep(0.001)

print(Fore.GREEN + "\n[✓] Scanner Loaded")
print(Fore.GREEN + "[✓] Ready\n")

# Common ports
COMMON_PORTS = [
    20, 21, 22, 23, 25, 53, 80,
    110, 123, 143, 443, 445,
    3306, 3389, 8080
]

# Get IP information
def get_ip_info(ip):
    url = f"http://ip-api.com/json/{ip}"

    try:
        response = requests.get(url).json()

        if response["status"] != "success":
            print(Fore.RED + "Could not fetch IP info.")
            return

        print(Fore.YELLOW + "\n=== IP INFORMATION ===")
        print(f"IP: {response.get('query')}")
        print(f"Country: {response.get('country')}")
        print(f"Region: {response.get('regionName')}")
        print(f"City: {response.get('city')}")
        print(f"ISP: {response.get('isp')}")
        print(f"Organization: {response.get('org')}")
        print(f"ASN: {response.get('as')}")

    except Exception as e:
        print(Fore.RED + f"Error fetching IP info: {e}")

# Reverse DNS lookup
def reverse_dns(ip):
    try:
        hostname = socket.gethostbyaddr(ip)

        print(Fore.YELLOW + "\n=== REVERSE DNS ===")
        print("Hostname:", hostname[0])

    except:
        print(Fore.YELLOW + "\n=== REVERSE DNS ===")
        print("No hostname found.")

# Scan a single port
def scan_port(ip, port):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)

    result = sock.connect_ex((ip, port))
    sock.close()

    if result == 0:
        return port

    return None

# Port scanning
def port_scan(ip):
    print(Fore.YELLOW + "\n=== PORT SCAN ===")

    open_ports = []

    with ThreadPoolExecutor(max_workers=100) as executor:
        results = executor.map(lambda p: scan_port(ip, p), COMMON_PORTS)

    for port in results:
        if port:
            open_ports.append(port)

    if open_ports:
        print(Fore.GREEN + f"Open ports: {open_ports}")
    else:
        print(Fore.RED + "No common open ports found.")

# Main function
def main():
    ip = input(Fore.CYAN + "Enter IP address: ")

    print(Fore.WHITE + f"\nScanning: {ip}")

    get_ip_info(ip)
    reverse_dns(ip)
    port_scan(ip)

# Run program
if __name__ == "__main__":
    main()

input(Fore.MAGENTA + "\nPress Enter to exit...")
