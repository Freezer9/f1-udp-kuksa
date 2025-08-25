import ctypes
from f1_data.packet import Packet
from f1_data.header import PacketHeader


class LapHistoryData(Packet):
    _fields_ = [
        ("m_lapTimeInMS", ctypes.c_uint32),  # Lap time in milliseconds
        # Sector 1 time in milliseconds
        ("m_sector1TimeInMS", ctypes.c_uint16),
        ("m_sector1TimeMinutes", ctypes.c_uint8),
        # Sector 2 time in milliseconds
        ("m_sector2TimeInMS", ctypes.c_uint16),
        ("m_sector2TimeMinutes", ctypes.c_uint8),
        # Sector 3 time in milliseconds
        ("m_sector3TimeInMS", ctypes.c_uint16),
        ("m_sector3TimeMinutes", ctypes.c_uint8),
        ("m_lapValidBitFlags", ctypes.c_uint8),
        # 0x01 bit set-lap valid,      0x02 bit set-sector 1 valid
        # 0x04 bit set-sector 2 valid, 0x08 bit set-sector 3 valid
    ]


class TyreStintHistoryData(Packet):
    _fields_ = [
        # Lap the tyre usage ends on (255 of current tyre)
        ("m_endLap", ctypes.c_uint8),
        # Actual tyres used by this driver
        ("m_tyreActualCompound", ctypes.c_uint8),
        # Visual tyres used by this driver
        ("m_tyreVisualCompound", ctypes.c_uint8),
    ]


class PacketSessionHistoryData(Packet):
    _fields_ = [
        ("m_header", PacketHeader),  # Header
        # Index of the car this lap data relates to
        ("m_carIdx", ctypes.c_uint8),
        # Num laps in the data (including current partial lap)
        ("m_numLaps", ctypes.c_uint8),
        # Number of tyre stints in the data
        ("m_numTyreStints", ctypes.c_uint8),
        # Lap the best lap time was achieved on
        ("m_bestLapTimeLapNum", ctypes.c_uint8),
        # Lap the best Sector 1 time was achieved on
        ("m_bestSector1LapNum", ctypes.c_uint8),
        # Lap the best Sector 2 time was achieved on
        ("m_bestSector2LapNum", ctypes.c_uint8),
        # Lap the best Sector 3 time was achieved on
        ("m_bestSector3LapNum", ctypes.c_uint8),
        ("m_lapHistoryData", LapHistoryData * 100),  # 100 laps of data max
        ("m_tyreStintsHistoryData", TyreStintHistoryData * 8),
    ]
