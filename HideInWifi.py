#!/usr/bin/env python3
import os
import sys
import subprocess
import time
import random

# Colors and Styling
BLUE = "\033[94m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
PURPLE = "\033[95m"
BOLD = "\033[1m"
END = "\033[0m"

VENDORS = {
    "Apple": "00:05:02",
    "Samsung": "00:00:f0",
    "Google": "da:a1:19",
    "Intel": "00:03:47"
}

def run_cmd(command):
    return subprocess.run(command, shell=True, capture_output=True, text=True)

def get_signal_bar(signal_strength):
    try:
        num = int(signal_strength) // 10
        return f"[{'|' * num}{' ' * (10 - num)}]"
    except:
        return "[          ]"

def main():
    if os.geteuid() != 0:
        print(f"{RED}[!] Error: Run with 'sudo python3 test.py'{END}")
        sys.exit(1)

    os.system('clear')
    # Using raw string (r) for ASCII art to avoid escape sequence warnings
    print(BLUE + BOLD + r"""
  ________  __                     __  ________         __                  
 /  _____/ /  |                   /  |/        |       /  |                 
/  |  __   ██ |   ______    _______██ |████████/______ ██/ __     __ ______ 
██ | /  |  ██ |  /      \  /       ██ |██ |__  /      \██ /  \   /  /      \
██ | ███ | ██ | /██████  |/███████ ██ |██    |/██████  ██ ██  \ /██/██████  |
██ | \ ██ |██ | ██ |  ██ |██      ██ |█████/ ██ |  ██/██ ██  \ /██/ ██    ██ |
██ \__| ██ |██ | ██ \__██ | ███████ ██ |██ |___██ |     ██ | ██  ██/ ████████/ 
 ██    ██/ ██ | ██    ██/ /       ██ |██       ██ |     ██ |  ██ ██/  ██       |
  ██████/  ██/   ██████/  ███████/ ██/ ████████/██/      ██/   ███/    ███████/ 
""" + END)
    print(f"{PURPLE}             >> PRO EDITION: Optimized Identity Masking <<{END}\n")

    print(f"{YELLOW}[*] Initializing Deep Scan (5 Seconds)... Please wait.{END}")
    run_cmd("nmcli device wifi rescan")
    time.sleep(5) 
    
    # Use -t (terse) and custom separator to parse accurately
    scan_cmd = run_cmd("nmcli -t -f SSID,SIGNAL,SECURITY device wifi list")
    raw_lines = [l.strip() for l in scan_cmd.stdout.split('\n') if l.strip()]
    
    unique_networks = {}
    for line in raw_lines:
        parts = line.split(':')
        if len(parts) < 3: continue
        
        ssid = parts[0]
        if not ssid: continue
        
        signal = int(parts[1])
        security = parts[2]
        
        if ssid not in unique_networks or signal > unique_networks[ssid]['signal']:
            unique_networks[ssid] = {'signal': signal, 'sec': security}

    if not unique_networks:
        print(f"{RED}[!] No networks found. Check your Wi-Fi interface.{END}")
        return

    # Fixed Table Print
    print(f"{BOLD}{'No.':<4} {'SSID':<25} {'STRENGTH':<15} {'SECURITY'}{END}")
    network_list = list(unique_networks.keys())
    for i, ssid in enumerate(network_list, 1):
        info = unique_networks[ssid]
        bar = get_signal_bar(info['signal'])
        print(f"{i:<4} {ssid:<25} {bar:<15} {info['sec']}")

    try:
        choice = int(input(f"\n{BLUE}[?] Select Target Number: {END}"))
        target_ssid = network_list[choice-1]
    except:
        sys.exit(f"{RED}[!] Invalid choice.{END}")

    print(f"\n{BOLD}Select Hardware Persona:{END}")
    vendor_keys = list(VENDORS.keys())
    for i, v in enumerate(vendor_keys, 1): 
        print(f" {i}. {v}")
    
    v_choice = input(f"{BLUE}[?] Choice (1-4, Default: Apple): {END}") or "1"
    vendor_name = vendor_keys[int(v_choice)-1]
    
    fake_name = input(f"{BLUE}[?] Name to show host (e.g. Work-Laptop): {END}") or f"{vendor_name}-Device"
    password = input(f"{BLUE}[?] Wi-Fi Password: {END}")

    print(f"\n{YELLOW}[*] Purging old profiles and generating spoofed {vendor_name} ID...{END}")
    
    # Clean old profile before adding new one
    subprocess.run(f"nmcli connection delete '{target_ssid}'", shell=True, capture_output=True)
    
    suffix = ':'.join(['%02x' % random.randint(0, 255) for _ in range(3)])
    spoofed_mac = f"{VENDORS[vendor_name]}:{suffix}"

    # Build connection profile
    run_cmd(f"nmcli connection add type wifi con-name '{target_ssid}' ifname wlan0 ssid '{target_ssid}'")
    run_cmd(f"nmcli connection modify '{target_ssid}' 802-11-wireless.cloned-mac-address {spoofed_mac}")
    run_cmd(f"nmcli connection modify '{target_ssid}' ipv4.dhcp-hostname '{fake_name}'")
    run_cmd(f"nmcli connection modify '{target_ssid}' wifi-sec.key-mgmt wpa-psk")
    run_cmd(f"nmcli connection modify '{target_ssid}' wifi-sec.psk '{password}'")

    print(f"{YELLOW}[*] Authenticating as '{fake_name}'...{END}")
    res = run_cmd(f"nmcli connection up '{target_ssid}'")

    if res.returncode == 0:
        print(f"\n{GREEN}{BOLD}[+] SUCCESS! You are now a Ghost on '{target_ssid}'.{END}")
        print(f"{GREEN}[+] Network Name: {fake_name} | MAC: {spoofed_mac}{END}")
    else:
        print(f"\n{RED}[!] FAILED. Wrong password or weak signal.{END}")
        run_cmd(f"nmcli connection delete '{target_ssid}'")

if __name__ == '__main__':
    try: 
        main()
    except KeyboardInterrupt: 
        print(f"\n{RED}[!] Operations aborted.{END}")
