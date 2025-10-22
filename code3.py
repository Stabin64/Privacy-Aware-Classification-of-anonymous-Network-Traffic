import requests
# TOR_EXIT_NODES_URL = "https://check.torproject.org/exit-addresses"

# def get_tor_exit_nodes():
#     response = requests.get(TOR_EXIT_NODES_URL)
#     return set(line.strip() for line in response.text.split("\n") if line and not line.startswith("#"))

# def is_tor_exit(ip):
#     return ip in get_tor_exit_nodes()

# ip = "171.25.193.25"
# print(f"Is {ip} a Tor exit node? {is_tor_exit(ip)}")

import socket

def reverse_dns(ip):
    try:
        hostname = socket.gethostbyaddr(ip)
        return hostname[0]
    except socket.herror:
        return "No hostname found"

ip = "8.8.8.8"
print(reverse_dns(ip))

