import ctypes
from f1_data.packet import Packet


class PacketHeader(Packet):
    _fields_ = [
        ("m_packetFormat", ctypes.c_uint16),  # 2024
        ("m_gameYear", ctypes.c_uint8),  # Game year - last two digits e.g. 24
        ("m_gameMajorVersion", ctypes.c_uint8),  # Game major version - "X.00"
        ("m_gameMinorVersion", ctypes.c_uint8),  # Game minor version - "1.XX"
        ("m_packetVersion", ctypes.c_uint8),
        # Version of this packet type, all start from 1
        # Identifier for the packet type, see below
        ("m_packetId", ctypes.c_uint8),
        # Unique identifier for the session
        ("m_sessionUID", ctypes.c_uint64),
        ("m_sessionTime", ctypes.c_float),  # Session timestamp
        ("m_frameIdentifier", ctypes.c_uint32),
        ("m_overallFrameIdentifier", ctypes.c_uint32),
        # Overall identifier for the frame the data was retrieved on, doesn't go back after flashbacks
        # Index of player's car in the array
        ("m_playerCarIndex", ctypes.c_uint8),
        ("m_secondaryPlayerCarIndex", ctypes.c_uint8),
        # Index of secondary player's car in the array (splitscreen)
        # 255 if no second player
    ]
