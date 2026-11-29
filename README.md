# Personal Firewall Using Python

A Python-based personal firewall that monitors network packets, evaluates firewall rules, logs network activity, and integrates with Windows Defender Firewall.

## 1. Project Overview

The **Personal Firewall Using Python** is a cybersecurity project designed to demonstrate how network traffic can be monitored, analysed, and controlled using Python.

The project uses Scapy to capture network packets, a custom rule engine to evaluate packet information, CSV logging to maintain network activity records, and Windows Defender Firewall to enforce outbound traffic-blocking rules.

It provides a practical introduction to network security, packet analysis, firewall rules, and traffic monitoring.

## 2. Objectives

- Monitor network traffic and capture IP packets.
- Identify source IP, destination IP, protocol, and port information.
- Create custom firewall rules to allow or block traffic.
- Maintain logs of network activity in CSV format.
- Integrate Python with Windows Defender Firewall.
- Understand the basic working principles of a firewall.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Main programming language |
| Scapy 2.8 | Network packet capturing and analysis |
| Npcap | Packet capture support on Windows |
| Windows 11 | Operating system |
| Windows Defender Firewall | System-level traffic blocking |
| CSV | Network activity logging |
| PowerShell | Firewall rule management |

## 4. System Requirements

**Hardware Requirements**
- Windows-compatible computer
- Minimum 4 GB RAM
- Network connection

**Software Requirements**
- Windows 10/11
- Python 3.12 or compatible version
- Scapy
- Npcap
- PowerShell with Administrator privileges

## 5. Project Architecture

The project consists of the following major components:

1. **Packet Sniffer:** Captures IP packets from the network using Scapy.
2. **Firewall Rule Engine:** Checks packet information against predefined blocking rules.
3. **Firewall Monitor:** Combines packet capturing, rule evaluation, and logging.
4. **CSV Logger:** Stores packet information and firewall decisions.
5. **Windows Firewall Integration:** Creates outbound blocking rules in Windows Defender Firewall.

### Working Flow

Network Traffic → Packet Sniffer → Packet Analysis → Firewall Rule Engine → ALLOW/BLOCK Decision → CSV Logging

Windows Defender Firewall separately enforces the configured system-level blocking rules.

## 6. Project Structure

```text
Personal-Firewall-Using-Python/
│
├── packet_sniffer.py
├── firewall_rules.py
├── firewall_monitor.py
├── logger.py
├── test_rules.py
├── windows_firewall.py
│
├── 01_Setup.png
├── 02_Packet_Sniffer.png
├── 03_firewall_rules.png
├── 04_firewall_monitor.png
├── 05_csv_logs.png
├── 06_windows_firewall.png
│
└── README.md
```

## 7. Implementation

### Module 1: Packet Sniffer

File: `packet_sniffer.py`

Uses Scapy to capture IP packets and extract:

- Source IP Address
- Destination IP Address
- Protocol (TCP, UDP, ICMP)
- Source Port
- Destination Port

### Module 2: Firewall Rule Engine

File: `firewall_rules.py`

Contains predefined firewall rules.

The current configuration blocks:
- TCP/UDP destination port values 21 and 23 through the Python rule check.
- Any source or destination IP explicitly added to the blocked IP list.
- Any protocol explicitly added to the blocked protocol list.

The rule engine returns either ALLOW or BLOCK.

### Module 3: Firewall Monitor

File: `firewall_monitor.py`

Combines packet capturing and rule evaluation.

It analyses captured packets, checks them against firewall rules, and displays the firewall decision in the terminal.

### Module 4: CSV Logger

File: `logger.py`

Stores network activity in a CSV file named `firewall_logs.csv`.

The log contains:

- Timestamp
- Source IP
- Destination IP
- Protocol
- Destination Port
- Firewall Action

### Module 5: Windows Firewall Integration

File: `windows_firewall.py`

Uses Python's subprocess module to execute PowerShell commands and create a Windows Defender Firewall rule.

The configured rule blocks outbound TCP traffic to remote ports 21 and 23.

## 8. Installation and Execution

### Step 1: Clone the Repository

```powershell
git clone https://github.com/rohaanSingh27/Personal-Firewall-Using-Python.git
```

```powershell
cd Personal-Firewall-Using-Python
```

### Step 2: Create a Virtual Environment

```powershell
python -m venv venv
```

### Step 3: Activate Virtual Environment

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

```powershell
.\venv\Scripts\activate
```

### Step 4: Install Dependencies

```powershell
python -m pip install scapy
```

Install Npcap separately to enable packet capturing on Windows.

### Step 5: Run Packet Sniffer

Open PowerShell as Administrator:

```powershell
python packet_sniffer.py
```

### Step 6: Test Firewall Rules

```powershell
python test_rules.py
```

### Step 7: Run Firewall Monitor

```powershell
python firewall_monitor.py
```

### Step 8: Configure Windows Firewall

Run `windows_firewall.py` from an Administrator PowerShell:

```powershell
python windows_firewall.py
```

Administrator privileges are required to create Windows Firewall rules.

## 9. Testing and Results

The project was tested on a Windows 11 environment.

| Test | Expected Result |
|---|---|
| Python environment verification | Successful |
| Packet capturing | Packets detected |
| Port 23 rule testing | BLOCK |
| Port 443 rule testing | ALLOW |
| Packet monitoring | Packet details displayed |
| CSV logging | Log file generated |
| Windows Firewall integration | Blocking rule created |

### Screenshots

**1. Environment Setup**

![Environment Setup](01_Setup.png)

**2. Packet Sniffer**

![Packet Sniffer](02_Packet_Sniffer.png)

**3. Firewall Rules Testing**

![Firewall Rules](03_firewall_rules.png)

**4. Firewall Monitoring**

![Firewall Monitor](04_firewall_monitor.png)

**5. CSV Logging**

![CSV Logs](05_csv_logs.png)

**6. Windows Firewall Integration**

![Windows Firewall](06_windows_firewall.png)

## 10. Advantages

- Helps understand practical network security concepts.
- Provides real-time packet monitoring during execution.
- Supports custom firewall rules.
- Maintains network activity logs.
- Integrates with Windows Defender Firewall.
- Uses Python libraries and built-in Windows security features.

## 11. Limitations

- Packet capturing requires appropriate permissions and Npcap.
- The Python rule engine
- The Python rule engine evaluates packet information but does not directly drop packets.
- Actual outbound traffic blocking is enforced through Windows Defender Firewall.
- The current implementation supports predefined rules rather than advanced dynamic filtering.

## 12. Future Scope

- Add a graphical user interface.
- Support dynamic IP blocking.
- Add configurable firewall rules.
- Implement advanced packet filtering.
- Add alert notifications for suspicious traffic.
- Generate graphical network activity reports.
- Improve traffic analysis and security monitoring.

## 13. Conclusion

The Personal Firewall Using Python project demonstrates fundamental concepts of firewall operation, network packet analysis, and traffic monitoring.

By combining Scapy, Python-based rule evaluation, CSV logging, and Windows Defender Firewall integration, the project provides practical experience in cybersecurity and network security.

It serves as a foundation for learning advanced firewall development, intrusion detection, and network security monitoring.
