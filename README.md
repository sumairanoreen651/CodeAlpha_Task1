Task 1 - Network Packet Sniffer
Tool Used: Python + Scapy on Kali Linux
What It Does:
This tool captures live network packets and shows Time, Protocol (TCP / UDP / ICMP), Source IP to Destination IP, and Packet Size.
How To Run:
sudo python3 sniffer.py
Output Example:
[15:16:33] UDP | 10.0.2.15 -> 192.168.11.2 | Size: 70 bytes
[15:16:33] ICMP | 10.0.2.15 -> 142.250.202.142 | Size: 98 bytes
Conclusion: Sniffer successfully captured live UDP and ICMP traffic.
