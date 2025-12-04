import socket
import can
import struct

UDP_IP = "0.0.0.0"
UDP_PORT = 5005

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((UDP_IP, UDP_PORT))

bus = can.Bus(channel='can0', bustype='socketcan')

print("Listening for UDP data...")

while True:
    data, addr = sock.recvfrom(1024)
    if len(data) >= 10:
        can_id = struct.unpack('>H', data[:2])[0]
        can_data = data[2:10]
        print(f"Received CAN ID: 0x{can_id:03X}, Data: {can_data.hex()}")

        msg = can.Message(arbitration_id=can_id, data=list(
            can_data), is_extended_id=False)
        try:
            bus.send(msg)
            print("Sent to CAN bus")
        except can.CanError:
            print("CAN send failed")
    else:
        print("Received packet too short")
