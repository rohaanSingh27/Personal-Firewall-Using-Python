
import csv
import os
from datetime import datetime

LOG_FILE = "firewall_logs.csv"

def log_packet(source, destination, protocol, port, action):

    file_exists = os.path.exists(LOG_FILE)

    with open(LOG_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Timestamp",
                "Source IP",
                "Destination IP",
                "Protocol",
                "Destination Port",
                "Action"
            ])

        writer.writerow([
            datetime.now(),
            source,
            destination,
            protocol,
            port,
            action
        ])
