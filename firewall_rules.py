
# Personal Firewall - Rule Engine

BLOCKED_IPS = []

BLOCKED_PORTS = [23, 21]

BLOCKED_PROTOCOLS = []

def check_packet(source_ip, destination_ip,
                 protocol, destination_port):

    if source_ip in BLOCKED_IPS or destination_ip in BLOCKED_IPS:
        return "BLOCK"

    if destination_port in BLOCKED_PORTS:
        return "BLOCK"

    if protocol in BLOCKED_PROTOCOLS:
        return "BLOCK"

    return "ALLOW"
