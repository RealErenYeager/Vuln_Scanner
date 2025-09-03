# 🔍 Vuln_Scanner

A simple Python-based **vulnerability scanner** that includes:  
- **Port Scanning** (with banner grabbing)  
- **SQL Injection testing** (basic payloads)  
- **XSS testing** (reflected XSS payloads)  
- **Reporting system** (saves results into `report.txt`)  

This project is designed for **learning purposes** in cybersecurity and penetration testing.

---

## 🚀 Features
- Multi-threaded **Port Scanner** (1–1024 range)
- Detects banners for open ports
- Basic **SQL Injection detection** using common payloads
- Basic **XSS detection** using reflected payloads
- Interactive **menu-driven interface**
- Saves scan results into `report.txt`

---

## 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/RealErenYeager/Vuln_Scanner.git
cd Vuln_Scanner
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```

---

## 🛠️ Usage

Run the scanner:

```bash
python vuln_scanner.py
```

You’ll see a menu like:

=== Basic Vulnerability Scanner ===
1. Port Scanner
2. SQL Injection Tester
3. XSS Tester
4. Save In Report
5. Exit

---

## Example Workflows

🔹 Port Scan
```bash
Enter target IP (e.g., 127.0.0.1): 127.0.0.1
[*] Scanning 127.0.0.1 for open ports...
[OPEN] Port 80 - Banner: Apache/2.4.41
```

🔹 SQL Injection Test
```bash
Enter target URL (e.g., http://example.com/page?id=1): http://testphp.vulnweb.com/listproducts.php?cat=1
[*] Testing for SQL Injection...
[VULNERABLE] Payload worked: ' OR '1'='1
```

🔹 XSS Test
```bash
Enter target URL (e.g., http://example.com/page?q=): http://testphp.vulnweb.com/listproducts.php?cat=
[*] Testing for XSS...
[VULNERABLE] Payload worked: <script>alert(1)</script>
```

🔹 Save Report
```bash
[+] Report saved to report.txt
```

---

## ⚠️ Disclaimer

This tool is for educational and testing purposes only.
Do NOT use it on systems you don’t own or without explicit permission.
The author is not responsible for any misuse or damage caused.

---

## 📜 License

This project is licensed under the MIT License.

---
