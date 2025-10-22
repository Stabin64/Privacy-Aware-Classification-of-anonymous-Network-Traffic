# Analyze Traffic Patterns
from scapy.all import sniff

def packet_callback(packet):
    if packet.haslayer("IP"):
        print(f"Source: {packet['IP'].src} → Destination: {packet['IP'].dst}")

sniff(prn=packet_callback, store=0)
