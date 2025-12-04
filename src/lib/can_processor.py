# Add at the top of processor.py
import socket
import struct
import ctypes
import time
from f1_data._HEADER_TYPE_ import PACKETS, HEADER_FIELD_TO_PACKET_TYPE
from lib.listener import Listener


class F1CANProcessor:
    def __init__(self, raspi_ip="192.168.1.2", raspi_port=5005, port=20777):
        self.listener = Listener(port)
        self.raspi_ip = raspi_ip
        self.raspi_port = raspi_port
        self.raspi_sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.packet_type_mapping = {}
        for _, packet_class in HEADER_FIELD_TO_PACKET_TYPE.items():
            packet_name = packet_class.__name__
            # Map to the PACKETS dictionary values
            if packet_name == 'PacketMotionData':
                self.packet_type_mapping[packet_name] = PACKETS['motion']
            elif packet_name == 'PacketSessionData':
                self.packet_type_mapping[packet_name] = PACKETS['session']
            elif packet_name == 'PacketLapData':
                self.packet_type_mapping[packet_name] = PACKETS['lapData']
            elif packet_name == 'PacketEventData':
                self.packet_type_mapping[packet_name] = PACKETS['event']
            elif packet_name == 'PacketParticipantsData':
                self.packet_type_mapping[packet_name] = PACKETS['participants']
            elif packet_name == 'PacketCarSetupData':
                self.packet_type_mapping[packet_name] = PACKETS['carSetups']
            elif packet_name == 'PacketCarTelemetryData':
                self.packet_type_mapping[packet_name] = PACKETS['carTelemetry']
            elif packet_name == 'PacketCarStatusData':
                self.packet_type_mapping[packet_name] = PACKETS['carStatus']
            elif packet_name == 'PacketFinalClassificationData':
                self.packet_type_mapping[packet_name] = PACKETS['finalClassification']
            elif packet_name == 'PacketLobbyInfoData':
                self.packet_type_mapping[packet_name] = PACKETS['lobbyInfo']
            elif packet_name == 'PacketCarDamageData':
                self.packet_type_mapping[packet_name] = PACKETS['carDamage']
            elif packet_name == 'PacketSessionHistoryData':
                self.packet_type_mapping[packet_name] = PACKETS['sessionHistory']
            elif packet_name == 'PacketTyreSetsData':
                self.packet_type_mapping[packet_name] = PACKETS['tyreSets']
            elif packet_name == 'PacketMotionExData':
                self.packet_type_mapping[packet_name] = PACKETS['motionEx']
            elif packet_name == 'PacketTimeTrialData':
                self.packet_type_mapping[packet_name] = PACKETS['timeTrial']

    def get_packet_type(self, packet):
        """Get packet type name from PACKETS mapping"""
        packet_name = type(packet).__name__
        return self.packet_type_mapping.get(packet_name, packet_name)

    def packet_to_dict(self, obj):
        """Convert packet to dictionary for JSON serialization"""
        if hasattr(obj, '_type_') and hasattr(obj, '_length_'):
            # This is a ctypes array
            return [self.packet_to_dict(obj[i]) for i in range(obj._length_)]

        # Handle ctypes structures
        elif hasattr(obj, '_fields_'):
            result = {}
            for field_name, _ in obj._fields_:
                try:
                    value = getattr(obj, field_name)
                    result[field_name] = self.packet_to_dict(value)
                except Exception as e:
                    result[field_name] = None
            return result

        # Handle basic ctypes types
        elif isinstance(obj, (ctypes.c_uint8, ctypes.c_uint16, ctypes.c_uint32, ctypes.c_uint64,
                              ctypes.c_int8, ctypes.c_int16, ctypes.c_int32, ctypes.c_int64,
                              ctypes.c_float, ctypes.c_double)):
            return obj.value

        # Handle arrays of basic types
        elif hasattr(obj, '__iter__') and not isinstance(obj, (str, bytes)):
            try:
                return [self.packet_to_dict(item) for item in obj]
            except:
                return str(obj)

        # Handle basic Python types
        else:
            return obj

    def send_to_raspi_can(self, player_car):
        """
        Serialize and send player car data to Raspberry Pi for CAN forwarding.
        Example: Send speed and RPM as CAN-like packet.
        """
        speed = int(player_car.get('m_speed', 0))
        rpm = int(player_car.get('m_engineRPM', 0))

        speed_payload = struct.pack(
            '>H', 0x18FA0302) + struct.pack('>H', speed)
        rpm_payload = struct.pack('>H', 0x18FA0302) + struct.pack('>H', rpm)

        self.raspi_sock.sendto(speed_payload, (self.raspi_ip, self.raspi_port))
        self.raspi_sock.sendto(rpm_payload, (self.raspi_ip, self.raspi_port))

    def udp_thread(self):
        print("F1 UDP listener started on port 20777")

        while True:
            try:
                data = self.listener.get()

                if data is not None:
                    _, packet = data
                    packet_type = self.get_packet_type(packet)
                    packet_data = self.packet_to_dict(packet)

                    # Extract player car data and send to Raspberry Pi CAN
                    if packet_type == PACKETS['carTelemetry']:
                        car_telemetry = packet_data.get(
                            'm_carTelemetryData', [])
                        PLAYER_INDEX = 7

                        if car_telemetry and len(car_telemetry) > PLAYER_INDEX:
                            player_car = car_telemetry[PLAYER_INDEX]
                            self.send_to_raspi_can(player_car)

            except Exception as e:
                print(f"UDP Error: {e}")
                time.sleep(0.001)
