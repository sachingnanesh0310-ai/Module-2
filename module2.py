
import socket
import subprocess
import platform
import shutil
import os
from datetime import datetime
from pathlib import Path

# ==========================================
# LINUX SECURITY TOOLS & RECONNAISSANCE LAB
# ==========================================

report = []

def log(message):
    print(message)
    report.append(str(message))

# 1. LINUX FUNDAMENTALS

def linux_fundamentals():
    log("\n========== LINUX FUNDAMENTALS ==========")

    if platform.system() != "Linux":
        log("Linux commands require Linux, WSL or Kali Linux.")
        log("Your current OS: " + platform.system())
        return

    commands = {
        "Current Directory": ["pwd"],
        "Files and Directories": ["ls", "-la"],
        "Current User": ["whoami"],
        "User ID and Groups": ["id"],
        "User Groups": ["groups"],
        "Running Processes": ["ps", "-eo", "pid,comm"],
        "Disk Information": ["df", "-h"]
    }

    for title, command in commands.items():
        log(f"\n--- {title} ---")

        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True,
                timeout=10
            )

            log(result.stdout or result.stderr)

        except Exception as error:
            log(f"Error: {error}")

    # File permission demonstration
    test_file = Path("linux_permission_demo.txt")
    test_file.write_text("Linux permission demonstration")

    permissions = oct(test_file.stat().st_mode & 0o777)

    log(f"\nDemo file: {test_file}")
    log(f"File permissions: {permissions}")

# 2. PASSIVE RECONNAISSANCE - DNS LOOKUP

def passive_recon():
    log("\n========== PASSIVE RECONNAISSANCE ==========")

    domain = input("Enter a domain name: ").strip()

    try:
        results = socket.getaddrinfo(domain, None)

        addresses = sorted(set(
            result[4][0] for result in results
        ))

        log(f"Domain: {domain}")

        for address in addresses:
            log(f"IP Address: {address}")

        log("Method: DNS lookup")
        log("Category: Passive information gathering")

    except socket.gaierror:
        log("Unable to resolve domain.")

# 3. ACTIVE RECONNAISSANCE - NMAP

def active_recon():
    log("\n========== ACTIVE RECONNAISSANCE ==========")

    if shutil.which("nmap") is None:
        log("Nmap is not installed.")
        log("Install it using: sudo apt install nmap")
        return

    target = input(
        "Enter your authorized private lab IP: "
    ).strip()

    import ipaddress

    try:
        ip = ipaddress.ip_address(target)

        if not (ip.is_private or ip.is_loopback or ip.is_link_local):
            log("Only private/local lab IP addresses are allowed.")
            return

    except ValueError:
        log("Enter a valid private/local IP address.")
        return

    confirmation = input(
        f"Do you own or have permission to test {target}? (yes/no): "
    ).strip().lower()

    if confirmation != "yes":
        log("Scan cancelled.")
        return

    log(f"Starting limited Nmap scan on {target}")

    try:
        result = subprocess.run(
            ["nmap", "-sT", "-F", "-T2", target],
            capture_output=True,
            text=True,
            timeout=120
        )

        log(result.stdout)

        if result.stderr:
            log(result.stderr)

    except subprocess.TimeoutExpired:
        log("Scan timed out.")

    except Exception as error:
        log(f"Nmap error: {error}")

# 4. NETWORK ENUMERATION

def network_enumeration():
    log("\n========== NETWORK ENUMERATION ==========")

    hostname = socket.gethostname()

    try:
        ip = socket.gethostbyname(hostname)
    except socket.error:
        ip = "Unavailable"

    log(f"Hostname: {hostname}")
    log(f"Local IP: {ip}")

    log("""
COMMON NETWORK PORTS:

21  - FTP
22  - SSH
23  - Telnet
25  - SMTP
53  - DNS
80  - HTTP
110 - POP3
143 - IMAP
443 - HTTPS
3306 - MySQL

COMMON PROTOCOLS:

TCP - Reliable communication
UDP - Connectionless communication
HTTP - Web communication
HTTPS - Secure web communication
DNS - Domain name resolution
DHCP - Automatic IP assignment
""")

# 5. WIRESHARK GUIDE

def wireshark_guide():
    log("\n========== WIRESHARK ==========")

    log("""
WIRESHARK:

Wireshark is a network packet analyzer.

STEPS:

1. Open Wireshark.
2. Select your own network interface.
3. Start packet capture.
4. Visit a website you control or are authorized to test.
5. Observe network packets.

USEFUL FILTERS:

dns
tcp
udp
http
tls
icmp

PURPOSE:

Analyze network traffic and understand
communication between devices.
""")

# 6. BURP SUITE GUIDE

def burp_guide():
    log("\n========== BURP SUITE ==========")

    log("""
BURP SUITE:

Burp Suite is a web application security testing tool.

STEPS:

1. Open Burp Suite Community Edition.
2. Select Temporary Project.
3. Start Burp.
4. Open its built-in browser.
5. Visit your own local test website.
6. Observe HTTP requests and responses.

IMPORTANT:

Use only localhost applications or websites
for which you have permission.

PURPOSE:

Understand HTTP requests, responses,
cookies and web security.
""")

# 7. OWASP ZAP GUIDE

def zap_guide():
    log("\n========== OWASP ZAP ==========")

    log("""
OWASP ZAP:

OWASP ZAP is a web application security scanner.

STEPS:

1. Open OWASP ZAP.
2. Start a new session.
3. Enter your own local test website.
4. Browse the website through ZAP.
5. Observe passive security alerts.
6. Review the findings.

PURPOSE:

Identify potential web security weaknesses.

Do not actively scan websites without permission.
""")

# 8. SECURITY FINDINGS

def security_findings():
    log("\n========== SECURITY FINDINGS ==========")

    log("""
SECURITY OBSERVATION CHECKLIST:

1. Check unnecessary open ports.
2. Identify outdated services.
3. Review file permissions.
4. Check user and group permissions.
5. Observe network traffic.
6. Review HTTP security headers.
7. Identify suspicious network activity.

RECOMMENDATIONS:

1. Disable unused services.
2. Use strong passwords.
3. Apply system updates.
4. Restrict unnecessary network access.
5. Use HTTPS.
6. Follow least privilege principles.
""")

# 9. GENERATE REPORT

def generate_report():
    log("\n========== GENERATING REPORT ==========")

    log(f"Date: {datetime.now()}")

    log("""
PROJECT: LINUX SECURITY TOOLS & RECONNAISSANCE

OBJECTIVES COMPLETED:

1. Studied Linux fundamentals.
2. Learned file permissions, users and groups.
3. Understood passive and active reconnaissance.
4. Performed DNS information gathering.
5. Learned Nmap network enumeration.
6. Studied Wireshark packet analysis.
7. Learned Burp Suite web testing.
8. Studied OWASP ZAP security testing.

CONCLUSION:

This practical lab introduced Linux fundamentals,
network reconnaissance and essential security tools.

The exercises demonstrate how to safely gather,
analyze and document security information in a
controlled environment.

All active testing must be restricted to
authorized laboratory systems.
""")

    filename = "Reconnaissance_Report.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("\n".join(report))

    print(f"\nReport saved successfully: {filename}")

# MAIN MENU

def main():

    print("\n======================================")
    print(" LINUX SECURITY & RECONNAISSANCE LAB")
    print("======================================")

    while True:

        print("""
1. Linux Fundamentals
2. Passive Reconnaissance (DNS)
3. Active Reconnaissance (Nmap)
4. Network Enumeration
5. Wireshark Guide
6. Burp Suite Guide
7. OWASP ZAP Guide
8. Security Findings
9. Generate Practical Report
10. Exit
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            linux_fundamentals()

        elif choice == "2":
            passive_recon()

        elif choice == "3":
            active_recon()

        elif choice == "4":
            network_enumeration()

        elif choice == "5":
            wireshark_guide()

        elif choice == "6":
            burp_guide()

        elif choice == "7":
            zap_guide()

        elif choice == "8":
            security_findings()

        elif choice == "9":
            generate_report()

        elif choice == "10":
            print("Exiting Linux Security Lab...")
            break

        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()