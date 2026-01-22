# OSPF Configuration Automator

A Python-based network automation tool using **Netmiko** to safely deploy OSPF configurations to Cisco IOS devices.

##  Overview
This script is designed for Network Engineers who need to push OSPF settings to multiple routers without creating duplicate configuration lines. It checks the current running configuration of each device before applying changes, ensuring **idempotency**.

##  Key Features
* **Idempotency Check:** Only pushes OSPF process IDs, Router IDs, or Network commands if they are missing from the current configuration.
* **Security:** Uses `getpass` for secure password entry (no hardcoded credentials).
* **Error Handling:** Robust connection management to handle authentication failures or device timeouts without crashing the script.
* **Batch Processing:** Collects all required changes and pushes them in a single configuration session.

##  Prerequisites
- Python 3.x
- Netmiko library (`pip install netmiko`)
- SSH enabled on your Cisco devices

##  How to Use
1.  Clone this repository:
    ```bash
    git clone [https://github.com/PrateekTanwaralt/cisco-ospf-automator)](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
    ```
2.  Run the script:
    ```bash
    python ospf_automator.py
    ```
3.  Follow the prompts to enter your credentials and the specific OSPF parameters (Process ID, Router ID, Networks, etc.).

##  Script Logic
The script follows a standard automation workflow to ensure stability:
1.  **Connect:** Establishes an SSH session via Netmiko.
2.  **Analyze:** Runs `show run | sec ospf` to parse the existing state.
3.  **Compare:** Checks if the user-inputted configuration already exists.
4.  **Execute:** Applies only the missing configuration lines.
5.  **Verify & Save:** Displays the final OSPF config and performs a `write memory` to NVRAM.

##  Disclaimer
*Always test automation scripts in a lab environment (like GNS3 or Cisco Modeling Labs) before running them on production hardware.*
