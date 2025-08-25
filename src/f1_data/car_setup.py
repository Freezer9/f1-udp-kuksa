import ctypes
from f1_data.packet import Packet
from f1_data.header import PacketHeader


class CarSetupData(Packet):
    _fields_ = [
        ("m_frontWing", ctypes.c_uint8),  # Front wing aero
        ("m_rearWing", ctypes.c_uint8),  # Rear wing aero
        # Differential adjustment on throttle (percentage)
        ("m_onThrottle", ctypes.c_uint8),
        # Differential adjustment off throttle (percentage)
        ("m_offThrottle", ctypes.c_uint8),
        # Front camber angle (suspension geometry)
        ("m_frontCamber", ctypes.c_float),
        # Rear camber angle (suspension geometry)
        ("m_rearCamber", ctypes.c_float),
        ("m_frontToe", ctypes.c_float),  # Front toe angle (suspension geometry)
        ("m_rearToe", ctypes.c_float),  # Rear toe angle (suspension geometry)
        ("m_frontSuspension", ctypes.c_uint8),  # Front suspension
        ("m_rearSuspension", ctypes.c_uint8),  # Rear suspension
        ("m_frontAntiRollBar", ctypes.c_uint8),  # Front anti-roll bar
        ("m_rearAntiRollBar", ctypes.c_uint8),  # Rear anti-roll bar
        ("m_frontSuspensionHeight", ctypes.c_uint8),  # Front ride height
        ("m_rearSuspensionHeight", ctypes.c_uint8),  # Rear ride height
        ("m_brakePressure", ctypes.c_uint8),  # Brake pressure (percentage)
        ("m_brakeBias", ctypes.c_uint8),  # Brake bias (percentage)
        ("m_engineBraking", ctypes.c_uint8),  # Engine braking (percentage)
        # Rear left tyre pressure (PSI)
        ("m_rearLeftTyrePressure", ctypes.c_float),
        # Rear right tyre pressure (PSI)
        ("m_rearRightTyrePressure", ctypes.c_float),
        # Front left tyre pressure (PSI)
        ("m_frontLeftTyrePressure", ctypes.c_float),
        # Front right tyre pressure (PSI)
        ("m_frontRightTyrePressure", ctypes.c_float),
        ("m_ballast", ctypes.c_uint8),  # Ballast
        ("m_fuelLoad", ctypes.c_float),  # Fuel load
    ]

    def __str__(self):
        string = ""
        for i in range(len(self._fields_)):
            string += str(self.get_value(self._fields_[i][0])) + " "
        return string

    def __repr__(self):
        string = ""
        for i in range(len(self._fields_)):
            string += str(self.get_value(self._fields_[i][0])) + " "
        return string


class PacketCarSetupData(Packet):
    _fields_ = [
        ("m_header", PacketHeader),  # Header
        ("m_carSetups", CarSetupData * 22),
        # Value of front wing after next pit stop - player only
        ("m_nextFrontWingValue", ctypes.c_float)
    ]
