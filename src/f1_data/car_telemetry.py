import ctypes
from f1_data.packet import Packet
from f1_data.header import PacketHeader


class CarTelemetryData(Packet):
    _fields_ = [
        ("m_speed", ctypes.c_uint16),  # Speed of car in kilometres per hour
        # Amount of throttle applied (0.0 to 1.0)
        ("m_throttle", ctypes.c_float),
        # Steering (-1.0 (full lock left) to 1.0 (full lock right))
        ("m_steer", ctypes.c_float),
        ("m_brake", ctypes.c_float),  # Amount of brake applied (0.0 to 1.0)
        ("m_clutch", ctypes.c_uint8),  # Amount of clutch applied (0 to 100)
        ("m_gear", ctypes.c_int8),  # Gear selected (1-8, N=0, R=-1)
        ("m_engineRPM", ctypes.c_uint16),  # Engine RPM
        ("m_drs", ctypes.c_uint8),  # 0 = off, 1 = on
        # Rev lights indicator (percentage)
        ("m_revLightsPercent", ctypes.c_uint8),
        # Rev lights (bit 0 = leftmost LED, bit 14 = rightmost LED)
        ("m_revLightsBitValue", ctypes.c_uint16),
        # Brakes temperature (celsius)
        ("m_brakesTemperature", ctypes.c_uint16 * 4),
        # Tyres surface temperature (celsius)
        ("m_tyresSurfaceTemperature", ctypes.c_uint8 * 4),
        # Tyres inner temperature (celsius)
        ("m_tyresInnerTemperature", ctypes.c_uint8 * 4),
        # Engine temperature (celsius)
        ("m_engineTemperature", ctypes.c_uint16),
        ("m_tyresPressure", ctypes.c_float * 4),  # Tyres pressure (PSI)
        # Driving surface, see appendices
        ("m_surfaceType", ctypes.c_uint8 * 4),
    ]


class PacketCarTelemetryData(Packet):
    _fields_ = [
        ("m_header", PacketHeader),  # Header
        ("m_carTelemetryData", CarTelemetryData * 22),
        # Index of MFD panel open - 255 = MFD closed
        ("m_mfdPanelIndex", ctypes.c_uint8),
        ("m_mfdPanelIndexSecondaryPlayer", ctypes.c_uint8),  # See above
        # Suggested gear for the player (1-8)
        ("m_suggestedGear", ctypes.c_int8),
    ]
