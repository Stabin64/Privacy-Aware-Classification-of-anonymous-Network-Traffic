import requests

TOR_EXIT_NODES_URL = "https://check.torproject.org/exit-addresses"

def get_tor_exit_nodes():
    response = requests.get(TOR_EXIT_NODES_URL)
    exit_nodes = set()
    
    for line in response.text.split("\n"):
        if line.startswith("ExitAddress"):
            exit_nodes.add(line.split()[1])  # Extract IP address
    
    return exit_nodes

def is_tor_user(ip):
    tor_nodes = get_tor_exit_nodes()
    return ip in tor_nodes

# Example usage
ip = "195.220.101.1"  # Example IP
print(f"Is {ip} a Tor user? {'Yes' if is_tor_user(ip) else 'No'}")
