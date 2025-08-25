import ctypes
from f1_data.packet import Packet
from f1_data.header import PacketHeader


class FinalClassificationData(Packet):
    _fields_ = [
        ("m_position", ctypes.c_uint8),  # Finishing position
        ("m_numLaps", ctypes.c_uint8),  # Number of laps completed
        ("m_gridPosition", ctypes.c_uint8),  # Grid position of the car
        ("m_points", ctypes.c_uint8),  # Number of points scored
        ("m_numPitStops", ctypes.c_uint8),  # Number of pit stops made
        ("m_resultStatus", ctypes.c_uint8),
        # Result status - 0 = invalid, 1 = inactive, 2 = active
        # 3 = finished, 4 = didnotfinish, 5 = disqualified
        # 6 = not classified, 7 = retired
        # Best lap time of the session in milliseconds
        ("m_bestLapTimeInMS", ctypes.c_uint32),
        # Total race time in seconds without penalties
        ("m_totalRaceTime", ctypes.c_double),
        # Total penalties accumulated in seconds
        ("m_penaltiesTime", ctypes.c_uint8),
        # Number of penalties applied to this driver
        ("m_numPenalties", ctypes.c_uint8),
        # Number of tyres stints up to maximum
        ("m_numTyreStints", ctypes.c_uint8),
        # Actual tyres used by this driver
        ("m_tyreStintsActual", ctypes.c_uint8 * 8),
        # Visual tyres used by this driver
        ("m_tyreStintsVisual", ctypes.c_uint8 * 8),
        # The lap number stints end on
        ("m_tyreStintsEndLaps", ctypes.c_uint8 * 8),
    ]


class PacketFinalClassificationData(Packet):
    _fields_ = [
        ("m_header", PacketHeader),  # Header
        # Number of cars in the final classification
        ("m_numCars", ctypes.c_uint8),
        ("m_classificationData", FinalClassificationData * 22),
    ]
