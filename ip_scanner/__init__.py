from .ip_scanner import IPScanner

def main():
    from argparse import ArgumentParser
    parser = ArgumentParser()
    parser.add_argument("--ip", type=str, default="192.168.18.1,192.168.100.1")
    parser.add_argument("--port", type=str, default="22")
    args = parser.parse_args()

    ports = args.port.split(",")
    ips = args.ip.split(",")

    scanner = IPScanner(ports=ports, ips=ips)
    scanner.start()
