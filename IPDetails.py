import requests

def get_ip_info(ip):
    response = requests.get(f"http://ipinfo.io/{ip}/json")
    data = response.json()
    return data

ip = "40.99.60.226"  #  IP (Google DNS)
info = get_ip_info(ip)
print(info)
