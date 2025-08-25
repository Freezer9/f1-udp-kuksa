import ctypes
from f1_data.packet import Packet
from f1_data.header import PacketHeader


class TyreSetData(Packet):
    _fields_ = [
        ("m_actualTyreCompound", ctypes.c_uint8),
        ("m_visualTyreCompound", ctypes.c_uint8),
        ("m_wear", ctypes.c_uint8),
        ("m_available", ctypes.c_uint8),
        ("m_recommendedSession", ctypes.c_uint8),
        ("m_lifeSpan", ctypes.c_uint8),
        ("m_usableLife", ctypes.c_uint8),
        ("m_lapDeltaTime", ctypes.c_int16),
        ("m_fitted", ctypes.c_uint8)
    ]


class PacketTyreSetsData(Packet):
    _fields_ = [
        ("m_header", PacketHeader),
        ("m_carIdx", ctypes.c_uint8),
        ("m_tyreSetData", TyreSetData*20),
        ("m_fittedIdx", ctypes.c_uint8)
    ]
