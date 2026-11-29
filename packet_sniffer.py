
from scapy.all import sniff, IP, TCP, UDP, ICMP

def analyze_packet(packet):

    if packet.haslayer(IP):

        source_ip = packet[IP].src
        destination_ip = packet[IP].dst

        if packet.haslayer(TCP):
            protocol = "TCP"
            source_port = packet[TCP].sport
            destination_port = packet[TCP].dport

        elif packet.haslayer(UDP):
            protocol = "UDP"
            source_port = packet[UDP].sport
            destination_port = packet[UDP].dport

        elif packet.haslayer(ICMP):
            protocol = "ICMP"
            source_port = "-"
            destination_port = "-"

        else:
            protocol = "OTHER"
            source_port = "-"
            destination_port = "-"

        print("\n---------- PACKET DETECTED ----------")
        print("Source IP      :", source_ip)
        print("Destination IP :", destination_ip)
        print("Protocol       :", protocol)
        print("Source Port    :", source_port)
        print("Destination Port:", destination_port)
        print("-------------------------------------")

print("PERSONAL FIREWALL - PACKET SNIFFER")
print("Capturing first 20 IP packets...")
print("Press Ctrl+C to stop.\n")

sniff(
    filter="ip",
    prn=analyze_packet,
    count=20,
    store=False
)

print("\nPacket capturing completed.")