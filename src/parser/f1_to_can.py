import struct


class F1ToCANConverter:
    def __init__(self):
        # Define CAN message IDs for different data types
        self.CAN_IDS = {
            'ENGINE_DATA': 0x100,      # RPM, Throttle, Engine Temp
            'VEHICLE_SPEED': 0x101,     # Speed, Gear
            'BRAKING_DATA': 0x102,      # Brake pressure, Brake temps
            'STEERING_DATA': 0x103,     # Steering angle
            'DRS_DATA': 0x104,          # DRS status
            'TIRE_DATA': 0x105,         # Tire temps and pressures
        }

    def telemetry_to_can_messages(self, player_data):
        """Convert F1 telemetry data to CAN messages"""
        can_messages = []

        # ENGINE_DATA CAN message (8 bytes)
        # Bytes 0-1: RPM (uint16), Bytes 2: Throttle (uint8, 0-100%),
        # Bytes 3-4: Engine temp (uint16), Bytes 5-7: Reserved
        engine_data = struct.pack('<HBH3B',
                                  player_data.m_engineRPM,                    # RPM
                                  int(player_data.m_throttle *
                                      100),          # Throttle %
                                  player_data.m_engineTemperature,            # Engine temp
                                  0, 0, 0                                     # Reserved bytes
                                  )
        can_messages.append({
            'id': self.CAN_IDS['ENGINE_DATA'],
            'data': engine_data,
            'description': f"RPM: {player_data.m_engineRPM}, Throttle: {player_data.m_throttle:.1%}, Temp: {player_data.m_engineTemperature}°C"
        })

        # VEHICLE_SPEED CAN message (8 bytes)
        # Bytes 0-1: Speed (uint16), Byte 2: Gear (int8), Bytes 3-7: Reserved
        speed_data = struct.pack('<HbB4B',
                                 player_data.m_speed,                        # Speed km/h
                                 player_data.m_gear,                         # Gear
                                 0,                                          # Reserved
                                 0, 0, 0, 0                                  # Reserved bytes
                                 )
        can_messages.append({
            'id': self.CAN_IDS['VEHICLE_SPEED'],
            'data': speed_data,
            'description': f"Speed: {player_data.m_speed} km/h, Gear: {player_data.m_gear}"
        })

        # BRAKING_DATA CAN message (8 bytes)
        # Byte 0: Brake % (uint8), Bytes 1-4: Brake temps FL,FR,RL,RR (uint16 each, but truncated to uint8)
        brake_data = struct.pack('<B4B3B',
                                 int(player_data.m_brake *
                                     100),             # Brake %
                                 # FL brake temp (scaled)
                                 min(255,
                                     player_data.m_brakesTemperature[0] // 4),
                                 # FR brake temp (scaled)
                                 min(255,
                                     player_data.m_brakesTemperature[1] // 4),
                                 # RL brake temp (scaled)
                                 min(255,
                                     player_data.m_brakesTemperature[2] // 4),
                                 # RR brake temp (scaled)
                                 min(255,
                                     player_data.m_brakesTemperature[3] // 4),
                                 0, 0, 0                                     # Reserved
                                 )
        can_messages.append({
            'id': self.CAN_IDS['BRAKING_DATA'],
            'data': brake_data,
            'description': f"Brake: {player_data.m_brake:.1%}, Temps: {list(player_data.m_brakesTemperature)}"
        })

        # STEERING_DATA CAN message (8 bytes)
        # Bytes 0-1: Steering angle * 1000 (int16, -1000 to +1000), Bytes 2-7: Reserved
        steering_data = struct.pack('<h6B',
                                    # Steering * 1000
                                    int(player_data.m_steer * 1000),
                                    0, 0, 0, 0, 0, 0                           # Reserved
                                    )
        can_messages.append({
            'id': self.CAN_IDS['STEERING_DATA'],
            'data': steering_data,
            'description': f"Steering: {player_data.m_steer:.3f} ({player_data.m_steer:.1%})"
        })

        # DRS_DATA CAN message (8 bytes)
        # Byte 0: DRS status, Byte 1: Rev lights %, Bytes 2-7: Reserved
        drs_data = struct.pack('<BB6B',
                               player_data.m_drs,                          # DRS on/off
                               player_data.m_revLightsPercent,             # Rev lights %
                               0, 0, 0, 0, 0, 0                           # Reserved
                               )
        can_messages.append({
            'id': self.CAN_IDS['DRS_DATA'],
            'data': drs_data,
            'description': f"DRS: {'ON' if player_data.m_drs else 'OFF'}, Rev Lights: {player_data.m_revLightsPercent}%"
        })

        return can_messages

    def print_can_message(self, can_msg):
        """Print CAN message in readable format"""
        data_hex = ' '.join([f'{b:02X}' for b in can_msg['data']])
        print(
            f"CAN ID: 0x{can_msg['id']:03X} | Data: {data_hex} | {can_msg['description']}")
