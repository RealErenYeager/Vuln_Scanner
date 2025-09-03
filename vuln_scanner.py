import socket
import threading
import requests

# -------------------------
# Port Scanner Module
# -------------------------
def scan_port(ip, port):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(0.5)
        result = sock.connect_ex((ip, port))
        if result == 0:
            try:
                banner = sock.recv(1024).decode().strip()
                finding = f"[OPEN] Port {port} - Banner: {banner}"
                print(finding)
                report.append(finding)
            except:
                finding = f"[OPEN] Port {port}"
                print(finding)
                report.append(finding)
        sock.close()
    except:
        pass

def run_port_scanner():
    target_ip = input("Enter target IP (e.g., 127.0.0.1): ")
    ports_to_scan = range(1, 1025)
    threads = []
    print(f"[*] Scanning {target_ip} for open ports...")
    report.append(f"\n=== Port Scan Report for {target_ip} ===")
    for port in ports_to_scan:
        t = threading.Thread(target=scan_port, args=(target_ip, port))
        threads.append(t)
        t.start()
    for t in threads:
        t.join()
    print("[*] Scan complete.")

# -------------------------
# SQL Injection Tester
# -------------------------
def run_sql_injection_tester():
    url = input("Enter target URL (e.g., http://example.com/page?id=1): ")

    payloads = ["'", "\"", "1 OR 1=1", "' OR '1'='1", "\" OR \"1\"=\"1"]

    print(f"[*] Testing {url} for SQL Injection...")
    report.append(f"\n=== SQL Injection Report for {url} ===")
    for payload in payloads:
        try:
            test_url = url + payload
            response = requests.get(test_url, timeout=5)
            content = response.text.lower()

            errors = [
                "you have an error in your sql syntax",
                "warning: mysql",
                "unclosed quotation mark",
                "quoted string not properly terminated",
                "sql syntax"
            ]

            if any(err in content for err in errors):
                finding = f"[VULNERABLE] Payload worked: {payload}"
                print(finding)
                report.append(finding)
            else:
                finding = f"[NOT VULNERABLE] Payload: {payload}"
                print(finding)
                report.append(finding)

        except requests.exceptions.RequestException as e:
            finding = f"[ERROR] {e}"
            print(finding)
            report.append(finding)

# -------------------------
# XSS Tester
# -------------------------
def run_xss_tester():
    url = input("Enter target URL (e.g., http://example.com/page?q=): ")

    payloads = [
        "<script>alert(1)</script>",
        "\"><script>alert(1)</script>",
        "'><img src=x onerror=alert(1)>",
        "<svg onload=alert(1)>"
    ]

    print(f"[*] Testing {url} for XSS...")
    report.append(f"\n=== XSS Report for {url} ===")
    for payload in payloads:
        try:
            test_url = url + payload
            response = requests.get(test_url, timeout=5)

            if payload in response.text:
                finding = f"[VULNERABLE] Payload worked: {payload}"
                print(finding)
                report.append(finding)
            else:
                finding = f"[NOT VULNERABLE] Payload: {payload}"
                print(finding)
                report.append(finding)

        except requests.exceptions.RequestException as e:
            finding = f"[ERROR] {e}"
            print(finding)
            report.append(finding)

# ------------------------
# Reporting system
# ------------------------
report = []

def save_report():
    with open("report.txt", "w") as f:
        f.write("=== Vulnerability Scanner Report ===\n\n")
        for entry in report:
            f.write(entry + "\n")
    print("[+] Report saved to report.txt")

# -------------------------
# Main Menu
# -------------------------
def main():
    while True:
        print("\n=== Basic Vulnerability Scanner ===")
        print("1. Port Scanner")
        print("2. SQL Injection Tester")
        print("3. XSS Tester")
        print("4. Save In Report")
        print("5. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            run_port_scanner()
        elif choice == "2":
            run_sql_injection_tester()
        elif choice == "3":
            run_xss_tester()
        elif choice == "4":
            save_report()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
