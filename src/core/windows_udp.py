import socket

UDP_IP = "192.168.1.2"  # Raspberry Pi IP
UDP_PORT = 5005

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Example: Send speed value
speed = 123  # Replace with your F1 UDP parsed value
data = speed.to_bytes(2, 'big')  # 2 bytes for speed

sock.sendto(data, (UDP_IP, UDP_PORT))
