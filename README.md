# IP Scanner

Scan local network for ips with specific ports

## Installation

```bash
pip install git+https://github.com/sunfounder/ip-scanner
```

## Usage

```bash
# Scan default ip 192.168.18.1 and 192.168.100.1 with default port 22
ip-scanner

# Scan ip 192.168.18.1 with port 22 and 80
ip-scanner --ip 192.168.18.1 --port 22,80

# Scan ip 192.168.18.1 with port 22 and 80, and ip 192.168.100.1 with port 22
ip-scanner --ip 192.168.18.1,192.168.100.1 --port 22,80
```

## Debug record

```bash
pip install .
```

## About SunFounder

SunFounder is a technology company focused on Raspberry Pi and Arduino open source community development. Committed to the promotion of open source culture, we strives to bring the fun of electronics making to people all around the world and enable everyone to be a maker. Our products include learning kits, development boards, robots, sensor modules and development tools. In addition to high quality products, SunFounder also offers video tutorials to help you make your own project. If you have interest in open source or making something cool, welcome to join us!

----------------------------------------------

## Contact us

website:
    www.sunfounder.com

E-mail:
    service@sunfounder.com, support@sunfounder.com

