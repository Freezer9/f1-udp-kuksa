from lib.listener import Listener
from lib.websocket import F1WebSocketServer
from f1_data._HEADER_TYPE_ import PACKETS, HEADER_FIELD_TO_PACKET_TYPE
from kuksa_client.grpc import VSSClient, Datapoint
from constant.vss_path import VSSPath
from pathlib import Path
import threading
import asyncio
import time
import ctypes


class F1DataProcessor:
    def __init__(
        self,
        port=20777,
        websocket_port=8765,
        host="localhost",
        enable_kuksa=False,
        kuksa_host="localhost",
        kuksa_port=5000,
        token=None,
        root_certificates=None
    ):
        self.listener = Listener(port)
        self.websocket_server = F1WebSocketServer(
            host=host, port=websocket_port)
        self.enable_kuksa = enable_kuksa
        self.kuksa_host = kuksa_host
        self.kuksa_port = kuksa_port
        self.token = token
        self.root_certificates = root_certificates
        self.vss_client = None

        # Create reverse mapping from packet class to type name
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

    def udp_thread(self):
        """Process UDP data and send to WebSocket"""
        print("F1 UDP listener started on port 20777")

        while True:
            try:
                data = self.listener.get()

                if data is not None:
                    _, packet = data
                    packet_type = self.get_packet_type(packet)

                    # Convert packet to dictionary for JSON serialization
                    packet_data = self.packet_to_dict(packet)

                    # Send to WebSocket
                    if not self.enable_kuksa:
                        self.websocket_server.add_data(
                            packet_type, packet_data)
                        # print(
                        #     f"Sent {packet_type} to {len(self.websocket_server.clients)} clients")

                    # Extract and send VSS data to KUKSA
                    if self.enable_kuksa:
                        vss_data = self.extract_vss_data(
                            packet_type, packet_data)
                        if vss_data:
                            self.send_to_kuksa(vss_data)
                            # print(f"Extracted {len(vss_data)} VSS data points")
                            # print(vss_data)

            except Exception as e:
                print(f"UDP Error: {e}")
                time.sleep(0.001)

    # //* KUKSA Integration
    def connect_kuksa(self):
        """Connect to KUKSA broker"""
        if not self.enable_kuksa:
            return

        try:
            self.vss_client = VSSClient(
                host=self.kuksa_host,
                port=self.kuksa_port,
                token=self.token,
                root_certificates=Path(
                    self.root_certificates) if self.root_certificates else None
            )
            self.vss_client.connect()
            print(
                f"Connected to KUKSA broker at {self.kuksa_host}:{self.kuksa_port}")
        except Exception as e:
            print(f"Failed to connect to KUKSA: {e}")
            self.enable_kuksa = False

    def extract_vss_data(self, packet_type, packet_data):
        """Extract relevant data for VSS paths from F1 packets"""
        vss_data = {}
        PLAYER_INDEX = 7

        # Extract data based on packet type
        if packet_type == PACKETS['carTelemetry']:
            # Car Telemetry Data - contains speed, RPM, temperatures, etc.
            car_telemetry = packet_data.get('m_carTelemetryData', [])
            car_header = packet_data.get(
                'm_header', {}).get('m_playerCarIndex', 0)

            if car_telemetry and len(car_telemetry) > 0:
                # Player is usually index 0
                player_car = car_telemetry[PLAYER_INDEX]

                # Speed (convert from m/s to km/h)
                if 'm_speed' in player_car:
                    vss_data[VSSPath.VEHICLE_SPEED] = player_car['m_speed']

                # Engine RPM
                if 'm_engineRPM' in player_car:
                    vss_data[VSSPath.VEHICLE_ENGINE_SPEED] = player_car['m_engineRPM']

                # Engine Temperature
                if 'm_engineTemperature' in player_car:
                    vss_data[VSSPath.VEHICLE_INSIDE_TEMPERATURE] = player_car['m_engineTemperature']

                # Tire Pressures (convert from PSI to kPa if needed)
                tire_pressures = ['m_tyresPressure']

                print("Tire Pressures Data:", player_car)
                for tire_field in tire_pressures:
                    if tire_field in player_car and len(player_car[tire_field]) >= 4:
                        tires = player_car[tire_field]
                        # RL
                        vss_data[VSSPath.VEHICLE_REAR_LEFT_TIRE] = tires[0]
                        # RR
                        vss_data[VSSPath.VEHICLE_REAR_RIGHT_TIRE] = tires[1]
                        # FL
                        vss_data[VSSPath.VEHICLE_FRONT_LEFT_TIRE] = tires[2]
                        # FR
                        vss_data[VSSPath.VEHICLE_FRONT_RIGHT_TIRE] = tires[3]

        elif packet_type == PACKETS['carStatus']:
            # Car Status Data - contains fuel level, etc.
            car_status = packet_data.get('m_carStatusData', [])
            if car_status and len(car_status) > 0:
                player_car = car_status[PLAYER_INDEX]

                MAX_ERS_JOULES = 4000000.0
                ers_joules = player_car['m_ersStoreEnergy']
                ers_percent = int(
                    round((ers_joules / MAX_ERS_JOULES) * 100))
                ers_percent = max(0, min(100, ers_percent))

                if 'm_ersStoreEnergy' in player_car:
                    vss_data[VSSPath.VEHICLE_STATEOFCHARGE_CURRENT] = ers_percent

                if 'm_ersStoreEnergy' in player_car:
                    estimated_range = ers_percent * 10
                    vss_data[VSSPath.VEHICLE_RANGE] = estimated_range

        elif packet_type == PACKETS['session']:
            # Session Data - contains track temperature, weather, etc.
            if 'm_trackTemperature' in packet_data:
                vss_data[VSSPath.VEHICLE_OUTSIDE_TEMPERATURE] = packet_data['m_trackTemperature']

        return vss_data

    def send_to_kuksa(self, vss_data):
        """Send data to KUKSA broker"""
        if not self.enable_kuksa or not self.vss_client or not vss_data:
            return

        try:
            # Prepare updates
            updates: dict[str, Datapoint] = {}
            for path, value in vss_data.items():
                if value is not None:
                    updates[path] = Datapoint(value)

            # Send updates to KUKSA
            for path, datapoint in updates.items():
                self.vss_client.set_current_values({
                    path: datapoint
                })

            # if updates:
            #     print(f"Sent {len(updates)} updates to KUKSA")

        except Exception as e:
            print(f"Failed to send data to KUKSA: {e}")

    async def start(self):
        """Start UDP listener and WebSocket server"""
        if self.enable_kuksa:
            self.connect_kuksa()

        # Start UDP thread
        udp_thread = threading.Thread(target=self.udp_thread, daemon=True)
        udp_thread.start()

        # Start WebSocket server
        if not self.enable_kuksa:
            await self.websocket_server.start()
        else:
            while True:
                await asyncio.sleep(1)
