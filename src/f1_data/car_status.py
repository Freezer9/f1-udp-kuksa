import ctypes
from f1_data.packet import Packet
from f1_data.header import PacketHeader


class CarStatusData(Packet):
    _fields_ = [
        ("m_tractionControl", ctypes.c_uint8),
        # Traction control - 0 = off, 1 = medium, 2 = full
        ("m_antiLockBrakes", ctypes.c_uint8),  # 0 (off) - 1 (on)
        ("m_fuelMix", ctypes.c_uint8),
        # Fuel mix - 0 = lean, 1 = standard, 2 = rich, 3 = max
        ("m_frontBrakeBias", ctypes.c_uint8),  # Front brake bias (percentage)
        ("m_pitLimiterStatus", ctypes.c_uint8),
        # Pit limiter status - 0 = off, 1 = on
        ("m_fuelInTank", ctypes.c_float),  # Current fuel mass
        ("m_fuelCapacity", ctypes.c_float),  # Fuel capacity
        ("m_fuelRemainingLaps", ctypes.c_float),
        # Fuel remaining in terms of laps (value on MFD)
        ("m_maxRPM", ctypes.c_uint16),  # Cars max RPM, point of rev limiter
        ("m_idleRPM", ctypes.c_uint16),  # Cars idle RPM
        ("m_maxGears", ctypes.c_uint8),  # Maximum number of gears
        ("m_drsAllowed", ctypes.c_uint8),  # 0 = not allowed, 1 = allowed
        ("m_drsActivationDistance", ctypes.c_uint16),
        # 0 = DRS not available, non-zero - DRS will be available
        # in [X] metres
        ("m_actualTyreCompound", ctypes.c_uint8),
        # F1 Modern - 16 = C5, 17 = C4, 18 = C3, 19 = C2, 20 = C1
        # 21 = C0, 7 = inter, 8 = wet
        # F1 Classic - 9 = dry, 10 = wet
        # F2 – 11 = super soft, 12 = soft, 13 = medium, 14 = hard
        # 15 = wet
        ("m_visualTyreCompound", ctypes.c_uint8),
        # F1 visual (can be different from actual compound)
        # 16 = soft, 17 = medium, 18 = hard, 7 = inter, 8 = wet
        # F1 Classic – same as above
        # F2 '19, 15 = wet, 19 – super soft, 20 = soft
        # 21 = medium , 22 = hard
        ("m_tyresAgeLaps", ctypes.c_uint8),
        # Age in laps of the current set of tyres
        ("m_vehicleFiaFlags", ctypes.c_int8),
        # -1 = invalid/unknown, 0 = none, 1 = green
        # 2 = blue, 3 = yellow
        ("m_enginePowerICE", ctypes.c_float),  # Engine power output of ICE (W)
        # Engine power output of MGU-K (W)
        ("m_enginePowerMGUK", ctypes.c_float),
        ("m_ersStoreEnergy", ctypes.c_float),  # ERS energy store in Joules
        ("m_ersDeployMode", ctypes.c_uint8),
        # ERS deployment mode, 0 = none, 1 = medium
        # 2 = hotlap, 3 = overtake
        ("m_ersHarvestedThisLapMGUK", ctypes.c_float),
        # ERS energy harvested this lap by MGU-K
        ("m_ersHarvestedThisLapMGUH", ctypes.c_float),
        # ERS energy harvested this lap by MGU-H
        ("m_ersDeployedThisLap", ctypes.c_float),
        # ERS energy deployed this lap
        ("m_networkPaused", ctypes.c_uint8),
        # Whether the car is paused in a network game
    ]


class PacketCarStatusData(Packet):
    _fields_ = [
        ("m_header", PacketHeader),  # Header
        ("m_carStatusData", CarStatusData * 22),
    ]
