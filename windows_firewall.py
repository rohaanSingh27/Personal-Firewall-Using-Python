
import subprocess

def block_tcp_ports(ports):

    port_list = ",".join(map(str, ports))

    command = (
        "New-NetFirewallRule "
        "-DisplayName 'PersonalFirewall-Python-Rule' "
        "-Direction Outbound "
        "-Action Block "
        "-Protocol TCP "
        f"-RemotePort {port_list} "
        "-Profile Any"
    )

    result = subprocess.run(
        ["powershell.exe", "-NoProfile", "-Command", command],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print("Windows Firewall rule created successfully!")
    else:
        print("Error:", result.stderr)


if __name__ == "__main__":
    block_tcp_ports([21, 23])
