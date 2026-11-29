
from scapy.all import sniff, IP, TCP, UDP, ICMP
from firewall_rules import check_packet
from logger import log_packet

def analyze_packet(packet):

    if not packet.haslayer(IP):
        return

    source_ip = packet[IP].src
    destination_ip = packet[IP].dst

    if packet.haslayer(TCP):
        protocol = "TCP"
        destination_port = packet[TCP].dport

    elif packet.haslayer(UDP):
        protocol = "UDP"
        destination_port = packet[UDP].dport

    elif packet.haslayer(ICMP):
        protocol = "ICMP"
        destination_port = None

    else:
        protocol = "OTHER"
        destination_port = None

    decision = check_packet(
        source_ip,
        destination_ip,
        protocol,
        destination_port
    )
    
    log_packet(
    source_ip,
    destination_ip,
    protocol,
    destination_port,
    decision
    )

    print("\n========== FIREWALL ALERT ==========")
    print("Source IP      :", source_ip)
    print("Destination IP :", destination_ip)
    print("Protocol       :", protocol)
    print("Destination Port:", destination_port)
    print("Firewall Action:", decision)
    print("====================================")


print("PERSONAL FIREWALL STARTED")
print("Monitoring network traffic...")
print("Press CTRL+C to stop.")

sniff(
    filter="ip",
    prn=analyze_packet,
    count=30,
    store=False
)

print("Monitoring completed.")
