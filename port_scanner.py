import socket
from common_ports import ports_and_services as common_ports

def _looks_like_ip(s):
    parts = s.split(".")
    if len(parts) != 4:
        return False
    for p in parts:
        if not p.isdigit():
            return False
    return True

def get_open_ports(target, port_range, verbose=False):
    if _looks_like_ip(target):
        for part in target.split("."):
            if not 0 <= int(part) <= 255:
                return "Error: Invalid IP address"
    try:
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        return "Error: Invalid hostname"

    open_ports = []
    start, end = port_range[0], port_range[1]
    for port in range(start, end + 1):
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            if sock.connect_ex((ip, port)) == 0:
                open_ports.append(port)
            sock.close()
        except Exception:
            continue

    if not verbose:
        return open_ports

    if _looks_like_ip(target):
        try:
            hostname = socket.gethostbyaddr(ip)[0]
            header = f"Open ports for {hostname} ({ip})"
        except Exception:
            header = f"Open ports for {ip}"
    else:
        header = f"Open ports for {target} ({ip})"

    output_lines = [header, "PORT     SERVICE"]
    for p in open_ports:
        service = common_ports.get(p, "unknown")
        output_lines.append(f"{p:<9}{service}")

    return "\n".join(output_lines)


