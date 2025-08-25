import ctypes
from f1_data.packet import Packet
from f1_data.header import PacketHeader


class ParticipantData(Packet):
    _fields_ = [
        ("m_aiControlled", ctypes.c_uint8),
        # Whether the vehicle is AI (1) or Human (0) controlled
        ("m_driverId", ctypes.c_uint8),
        # Driver id - see appendix, 255 if network human
        ("m_networkId", ctypes.c_uint8),
        # Network id – unique identifier for network players
        ("m_teamId", ctypes.c_uint8),  # Team id - see appendix
        # My team flag – 1 = My Team, 0 = otherwise
        ("m_myTeam", ctypes.c_uint8),
        ("m_raceNumber", ctypes.c_uint8),  # Race number of the car
        ("m_nationality", ctypes.c_uint8),  # Nationality of the driver
        ("m_name", ctypes.c_char * 48),
        # Name of participant in UTF-8 format – null terminated
        # Will be truncated with … (U+2026) if too long
        ("m_yourTelemetry", ctypes.c_uint8),
        # The player's UDP setting, 0 = restricted, 1 = public
        ("m_showOnlineNames", ctypes.c_uint8),
        # The player's show online names setting, 0 = off, 1 = on
        ("m_techLevel", ctypes.c_uint16),
        # F1 World tech level
        ("m_platform", ctypes.c_uint8)
        # 1 = Steam, 3 = PlayStation, 4 = Xbox, 6 = Origin, 255 = unknown
    ]


class PacketParticipantsData(Packet):
    _fields_ = [
        ("m_header", PacketHeader),  # Header
        ("m_numActiveCars", ctypes.c_uint8),
        # Number of active cars in the data – should match number of
        # cars on HUD
        ("m_participants", ParticipantData * 22),
    ]
