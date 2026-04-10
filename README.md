# 👻 GhostDrive v2.1 (God-Mode)
**Advanced Network Identity Obfuscation Tool for Kali Linux**

GhostDrive is a powerful Python-based CLI tool designed to make your Kali Linux machine completely anonymous on any Wi-Fi network. It masks your presence by simultaneously spoofing your **Hardware ID (MAC Address)** and your **Network Display Name (DHCP Hostname)**.

---

## 🚀 Features
- **Deep Stealth Scan:** Performs a 5-second active scan to find all nearby networks, filtering duplicates to show only the strongest signals.
- **Hardware Persona Masking:** Mimic real devices by choosing MAC addresses from vendors like **Apple, Samsung, Google, Microsoft, or Sony**.
- **DHCP Hostname Spoofing:** Change the name visible to the router (e.g., `Android443`) while keeping your internal system name as `Komo`.
- **Identity Verification:** Automatically confirms and displays your spoofed identity once the connection is active.
- **Self-Destruct Mode:** Option to wipe the connection profile upon exit, leaving zero logs or traces on your system.
- **Clean CLI Interface:** Professional ASCII art and color-coded status indicators.

---

## 🛠️ Prerequisites
- **OS:** Kali Linux (or any Debian-based distro with `NetworkManager`)
- **Python:** 3.x
- **Tools:** `nmcli` (Pre-installed in Kali)

---

## 📦 Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Maringboy1/HideInWifi.git
   cd HideInWifi
   sudo python3 HideInWifi.py
