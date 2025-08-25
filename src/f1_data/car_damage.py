import ctypes
from f1_data.packet import Packet
from f1_data.header import PacketHeader


class CarDamageData(Packet):
    _fields_ = [
        ("m_tyresWear", ctypes.c_float * 4),  # Tyre wear (percentage)
        ("m_tyresDamage", ctypes.c_uint8 * 4),  # Tyre damage (percentage)
        ("m_brakesDamage", ctypes.c_uint8 * 4),  # Brakes damage (percentage)
        # Front left wing damage (percentage)
        ("m_frontLeftWingDamage", ctypes.c_uint8),
        # Front right wing damage (percentage)
        ("m_frontRightWingDamage", ctypes.c_uint8),
        ("m_rearWingDamage", ctypes.c_uint8),  # Rear wing damage (percentage)
        ("m_floorDamage", ctypes.c_uint8),  # Floor damage (percentage)
        ("m_diffuserDamage", ctypes.c_uint8),  # Diffuser damage (percentage)
        ("m_sidepodDamage", ctypes.c_uint8),  # Sidepod damage (percentage)
        # Indicator for DRS fault, 0 = OK, 1 = fault
        ("m_drsFault", ctypes.c_uint8),
        # Indicator for ERS fault, 0 = OK, 1 = fault
        ("m_ersFault", ctypes.c_uint8),
        ("m_gearBoxDamage", ctypes.c_uint8),  # Gear box damage (percentage)
        ("m_engineDamage", ctypes.c_uint8),  # Engine damage (percentage)
        # Engine wear MGU-H (percentage)
        ("m_engineMGUHWear", ctypes.c_uint8),
        ("m_engineESWear", ctypes.c_uint8),  # Engine wear ES (percentage)
        ("m_engineCEWear", ctypes.c_uint8),  # Engine wear CE (percentage)
        ("m_engineICEWear", ctypes.c_uint8),  # Engine wear ICE (percentage)
        # Engine wear MGU-K (percentage)
        ("m_engineMGUKWear", ctypes.c_uint8),
        ("m_engineTCWear", ctypes.c_uint8),  # Engine wear TC (percentage)
        ("m_engineBlown", ctypes.c_uint8),  # Engine blown, 0 = OK, 1 = fault
        ("m_engineSeized", ctypes.c_uint8),  # Engine seized, 0 = OK, 1 = fault
    ]


class PacketCarDamageData(Packet):
    _fields_ = [
        ("m_header", PacketHeader),  # Header
        ("m_carDamageData", CarDamageData * 22),
    ]
