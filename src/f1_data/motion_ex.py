import ctypes
from f1_data.packet import Packet
from f1_data.header import PacketHeader


class PacketMotionExData(Packet):
    _fields_ = [
        ("m_header", PacketHeader),  # Header
        # Extra player car ONLY data
        # Note: All wheel arrays have the following order:
        ("m_suspensionPosition", ctypes.c_float * 4),
        ("m_suspensionVelocity", ctypes.c_float * 4),  # RL, RR, FL, FR
        ("m_suspensionAcceleration", ctypes.c_float * 4),  # RL, RR, FL, FR
        ("m_wheelSpeed", ctypes.c_float * 4),  # Speed of each wheel
        ("m_wheelSlipRatio", ctypes.c_float * 4),  # Slip ratio for each wheel
        ("m_wheelSlipAngle", ctypes.c_float * 4),  # Slip angles for each wheel
        # Lateral forces for each wheel
        ("m_wheelLatForce", ctypes.c_float * 4),
        # Longitudinal forces for each wheel
        ("m_wheelLongForce", ctypes.c_float * 4),
        # Height of centre of gravity above ground
        ("m_heightOfCOGAboveGround", ctypes.c_float),
        # Velocity in local space – metres/s
        ("m_localVelocityX", ctypes.c_float),
        ("m_localVelocityY", ctypes.c_float),  # Velocity in local space
        ("m_localVelocityZ", ctypes.c_float),  # Velocity in local space
        # Angular velocity x-component – radians/s
        ("m_angularVelocityX", ctypes.c_float),
        ("m_angularVelocityY", ctypes.c_float),  # Angular velocity y-component
        ("m_angularVelocityZ", ctypes.c_float),  # Angular velocity z-component
        # Angular acceleration x-component – radians/s/s
        ("m_angularAccelerationX", ctypes.c_float),
        # Angular acceleration y-component
        ("m_angularAccelerationY", ctypes.c_float),
        # Angular acceleration z-component
        ("m_angularAccelerationZ", ctypes.c_float),
        # Current front wheels angle in radians
        ("m_frontWheelsAngle", ctypes.c_float),
        # Vertical forces for each wheel
        ("m_wheelVertForce", ctypes.c_float * 4),
        # Front plank edge height above road surface
        ("m_frontAeroHeight", ctypes.c_float),
        # Rear plank edge height above road surface
        ("m_rearAeroHeight", ctypes.c_float),
        # Roll angle of the front suspension
        ("m_frontRollAngle", ctypes.c_float),
        # Roll angle of the rear suspension
        ("m_rearRollAngle", ctypes.c_float),
        # Yaw angle of the chassis relative to the direction of motion - radians
        ("m_chassisYaw", ctypes.c_float),
    ]
