"""
OSPF Configuration Automator
----------------------------
This script automates the deployment of OSPF configurations on Cisco IOS devices.
It performs an idempotency check to ensure commands are only pushed if they 
do not already exist in the running configuration.

Requirements:
    - Python 3.x
    - Netmiko library (pip install netmiko)
    - SSH enabled on target network devices

"""

from netmiko import ConnectHandler
from getpass import getpass
from netmiko import NetmikoAuthenticationException, NetMikoTimeoutException

username = input("Enter your Username: ")
password = getpass('Enter your Password: ')


routerinfo = int(input('Enter the number of routers you would like to configure: '))
process_id = input("Enter the process id of ospf: ") #  If the process id will be same keep it here else make this variable inside the loop

for router_count in range(0, routerinfo):
    ip = input("Enter the ip address of device you would like to connect to: ")

    router = {
        "device_type" : "cisco_ios",
        "host" : ip ,
        "username" : username , 
        "password" : password

    }

    try :
        ssh = ConnectHandler(**router)
        print(f"Connected to router {ip}")

        curr_conf = ssh.send_command("show run | sec ospf") # Will get the current ospf config (if any)

        
        
        config_commands = []
        # check if ospf process exists
        if f"router ospf {process_id}" not in curr_conf:
            config_commands.append(f"router ospf {process_id}")
        
        router_id = input("Enter the router id: ")
        # check if router id exists
        if f"router-id {router_id}" not in curr_conf:
            config_commands.append(f"router-id {router_id}")
        
        networks = int(input("Enter the number of networks you would like to advertise in OSPF: "))
        for ospf in range(networks) :
            nw_id = input("Enter the network id: ")
            wild_mask = input("Enter the wildcard mask: ")
            area_id = input("Enter the area id: ")

            network_command = f"network {nw_id} {wild_mask} area {area_id}"

            if network_command not in curr_conf :
                config_commands.append(f"router ospf {process_id}") # This is only because if you just want to add a network then without the process id it will not go into ospf config mode
                config_commands.append(network_command)
            else :
                print("skipping as config already exists!")

        # if config is needed to be done
        if config_commands :
            print("Applying missing OSPF configuration...")
            output = ssh.send_config_set(config_commands)
            print(output)

            print("Saving configuration to NVRAM...") 
            ssh.save_config()  # this is for saving the config (remove if not needed)
        else :
            print("OSPF already configured no need of it.!")

        print(ssh.send_command("show run | section router ospf"))

        ssh.disconnect()
        
    except (NetmikoAuthenticationException, NetMikoTimeoutException) as e:
        print(f"Failed to connect to device {ip}:{e}")
        continue