
from firewall_rules import check_packet

result = check_packet(
    "192.168.0.118",
    "172.64.155.209",
    "TCP",
    23
)

print("Firewall Decision:", result)
