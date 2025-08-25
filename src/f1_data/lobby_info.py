import ctypes
from f1_data.packet import Packet
from f1_data.header import PacketHeader


class LobbyInfoData(Packet):
    _fields_ = [
        ("m_aiControlled", ctypes.c_uint8),
        # Whether the vehicle is AI (1) or Human (0) controlled
        ("m_teamId", ctypes.c_uint8),
        # Team id - see appendix (255 if no team currently selected)
        ("m_nationality", ctypes.c_uint8),  # Nationality of the driver
        ("m_platform", ctypes.c_uint8),
        # 1 = Steam, 3 = PlayStation, 4 = Xbox, 6 = Origin, 255 = unknown
        ("m_name", ctypes.c_char * 48),
        # Name of participant in UTF-8 format – null terminated
        # Will be truncated with ... (U+2026) if too long
        ("m_carNumber", ctypes.c_uint8),  # Car number of the player
        ("m_yourTelemetry", ctypes.c_uint8),
        # The player's UDP setting, 0 = restricted, 1 = public
        ("m_showOnlineNames", ctypes.c_uint8),
        # The player's show online names setting, 0 = off, 1 = on
        ("m_techLevel", ctypes.c_uint16),  # F1 World tech level
        ("m_readyStatus", ctypes.c_uint8),
        # 0 = not ready, 1 = ready, 2 = spectating
    ]


class PacketLobbyInfoData(Packet):
    _fields_ = [
        ("m_header", PacketHeader),  # Header
        # Packet specific data
        ("m_numPlayers", ctypes.c_uint8),
        # Number of players in the lobby data
        ("m_lobbyPlayers", LobbyInfoData * 22),
    ]
