import requests

def get_ip_info(ip):
    url = f"http://ip-api.com/json/{ip}"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        return data
    else:
        return {"error": "Unable to fetch IP details"}

ip_address = "8.8.8.8"
ip_info = get_ip_info(ip_address)

print("IP Information:",ip_info)
# for key, value in ip_info.items():
#     print(f"{key}: {value}")
