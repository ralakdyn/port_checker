from typing import Type


ports = [21,22,23,80,443]
web_ports = [80,443,8080]

def check_ports(ports_list):
    for port in ports_list:
        if port == 23:
            print(f"Warning: port {port} is Telnet")
        elif port==21:
            print(f"Warning: port {port} is FTP")
        elif port==80:
            print(f"Warning: port {port} is HTTP")
        else:
            print(f"Port {port} is OK")

check_ports(ports)
check_ports(web_ports)

while True:
    answer = input("Enter a port to check (or q to quit): ")
    if answer == "q":
        break
    try:
        check_ports([int(answer)])
    except ValueError:
        print("Use a Number")