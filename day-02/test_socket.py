
import socket

hostname = "google.com"

try:
    ip = socket.gethostbyname(hostname)
    print("Hostname:", hostname)
    print("Resolved IP:", ip)

except socket.gaierror:
    print("DNS resolution failed")
