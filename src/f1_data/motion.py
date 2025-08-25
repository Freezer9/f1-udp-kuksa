import ctypes
from f1_data.packet import Packet
from f1_data.header import PacketHeader


class CarMotionData(Packet):
    _fields_ = [
        # World space X position - metres
        ("m_worldPositionX", ctypes.c_float),
        ("m_worldPositionY", ctypes.c_float),           # World space Y position
        ("m_worldPositionZ", ctypes.c_float),           # World space Z position
        # Velocity in world space X – metres/s
        ("m_worldVelocityX", ctypes.c_float),
        # Velocity in world space Y
        ("m_worldVelocityY", ctypes.c_float),
        # Velocity in world space Z
        ("m_worldVelocityZ", ctypes.c_float),
        # World space forward X direction (normalised)
        ("m_worldForwardDirX", ctypes.c_int16),
        # World space forward Y direction (normalised)
        ("m_worldForwardDirY", ctypes.c_int16),
        # World space forward Z direction (normalised)
        ("m_worldForwardDirZ", ctypes.c_int16),
        # World space right X direction (normalised)
        ("m_worldRightDirX", ctypes.c_int16),
        # World space right Y direction (normalised)
        ("m_worldRightDirY", ctypes.c_int16),
        # World space right Z direction (normalised)
        ("m_worldRightDirZ", ctypes.c_int16),
        # Lateral G-Force component
        ("m_gForceLateral", ctypes.c_float),
        # Longitudinal G-Force component
        ("m_gForceLongitudinal", ctypes.c_float),
        # Vertical G-Force component
        ("m_gForceVertical", ctypes.c_float),
        ("m_yaw", ctypes.c_float),                      # Yaw angle in radians
        # Pitch angle in radians
        ("m_pitch", ctypes.c_float),
        ("m_roll", ctypes.c_float),                     # Roll angle in radians
    ]


class PacketMotionData(Packet):
    _fields_ = [
        ("m_header", PacketHeader),                         # Header
        # Data for all cars on track
        ("m_carMotionData", CarMotionData * 22),
    ]
