import nmap
import sys

def run_network_scan(target_range):
    nm = nmap.PortScanner()
    
    print(f"[*] Scanning network: {target_range}...")
    # -sn: Ping scan (discovery)
    nm.scan(hosts=target_range, arguments='-sn')
    hosts_list = nm.all_hosts()
    
    if not hosts_list:
        print("[-] No devices found.")
        return

    print(f"[+] Found {len(hosts_list)} devices. Starting deep scan (this may take time)...")

    for host in hosts_list:
        print(f"\n{'='*50}\n[!] Analyzing: {host}\n{'='*50}")
        
        # -sV: Version detection
        # -O: OS detection
        # --script vuln: Check for known vulnerabilities
        nm.scan(host, arguments='-sV -O --script vuln')
        
        if host in nm.all_hosts():
            data = nm[host]
            
            # Print Device Info
            print(f"Status: {data.state()}")
            print(f"OS Match: {data.get('osmatch', 'Unknown')}")
            
            # Print Port/Service Info
            for proto in data.all_protocols():
                ports = data[proto].keys()
                for port in ports:
                    svc = data[proto][port]
                    print(f"Port {port}/{proto} [{svc['state']}]: {svc['name']} (Version: {svc['version']})")
            
            # Print Vulnerabilities (if any scripts returned output)
            if 'hostscript' in data:
                print("\n[!] Vulnerability Scan Results:")
                for script in data['hostscript']:
                    print(f"    - {script['id']}: {script['output'].strip()}")

if __name__ == "__main__":
    # Change the network range to match your local subnet
    TARGET = "192.168.1.0/24" 
    run_network_scan(TARGET)
