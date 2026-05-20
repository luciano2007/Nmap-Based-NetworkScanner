# Nmap-Based NetworkScanner

A lightweight, automated Python utility designed for local network discovery and security assessment. This tool identifies active devices on your local network, maps their services, detects OS versions, and flags known vulnerabilities.

---

## 🚀 Features
* **Rapid Device Discovery:** Quickly scans a specified network range (CIDR) to identify all live hosts.
* **Deep Service Analysis:** Probes active devices to determine operating systems, running services, and specific software versions using Nmap.
* **Vulnerability Detection:** Integrates Nmap’s vulnerability scripting engine (`--script vuln`) to flag known security risks.
* **Clean Output:** Processes complex scan data into a readable, organized report.

## 🛠 Prerequisites
This script requires [Nmap](https://nmap.org/) to be installed on your system:

* **Ubuntu/Debian:** `sudo apt install nmap`
* **macOS:** `brew install nmap`
* **Python Library:** Install the required wrapper:
  ```bash
  pip install python-nmap
💻 Usage
Ensure you have the necessary permissions (running with sudo or Administrator privileges is often required for deep scans).

Edit the TARGET variable in the script to match your local subnet (e.g., "192.168.1.0/24").

Run the script:

Bash
sudo python3 scanner.py
⚠️ Disclaimer
This tool is intended for educational purposes and authorized security auditing only. Always obtain explicit permission before scanning any network that you do not own or manage. The author is not responsible for any misuse of this software.

⚖️ License
Distributed under the MIT License.


### Why this will look better:
* **Headings (`#`, `##`):** These create the large, bold section titles.
* **Lists (`*`):** These create the bullet points so the features don't run together.
* **Code Blocks (
http://googleusercontent.com/immersive_entry_chip/0
