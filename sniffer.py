from scapy.all import sniff, IP, TCP, UDP, ICMP
from datetime import datetime

def process_packet(packet):
    if IP in packet:
        src_ip = packet[IP].src
        dst_ip = packet[IP].dst
        time = datetime.now().strftime("%H:%M:%S")
        protocol = "Other"
        if TCP in packet:
            protocol = "TCP"
        elif UDP in packet:
            protocol = "UDP"
        elif ICMP in packet:
            protocol = "ICMP"
        print(f"[{time}] {protocol} | {src_ip} -> {dst_ip} | Size: {len(packet)} bytes")

print("=== Sniffer Started ===")
sniff(prn=process_packet, count=50, store=False)
