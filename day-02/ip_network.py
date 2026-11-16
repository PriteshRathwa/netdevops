
import ipaddress

# Network configuration
network = ipaddress.ip_network("192.168.1.0/24")

print("Network:", network)
print("Subnet Mask:", network.netmask)
print("Broadcast Address:", network.broadcast_address)
print("Total Addresses:", network.num_addresses)
print("Usable Hosts:", network.num_addresses - 2)

# Check an IP address
ip = ipaddress.ip_address("192.168.1.10")

if ip in network:
    print(f"{ip} belongs to {network}")
else:
    print(f"{ip} does not belong to {network}")
