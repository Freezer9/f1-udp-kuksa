import ctypes
from f1_data.packet import Packet, PacketMixin
from f1_data.header import PacketHeader


class FastestLap(Packet):
    _fields_ = [
        # Vehicle index of car achieving fastest lap
        ("vehicleIdx", ctypes.c_uint8),
        ("lapTime", ctypes.c_float),  # Lap time is in seconds
    ]


class Retirement(Packet):
    _fields_ = [
        ("vehicleIdx", ctypes.c_uint8),  # Vehicle index of car retiring
    ]


class TeamMateInPits(Packet):
    _fields_ = [
        ("vehicleIdx", ctypes.c_uint8),  # Vehicle index of team mate
    ]


class RaceWinner(Packet):
    _fields_ = [
        ("vehicleIdx", ctypes.c_uint8),  # Vehicle index of the race winner
    ]


class Penalty(Packet):
    _fields_ = [
        ("penaltyType", ctypes.c_uint8),  # Penalty type – see Appendices
        # Infringement type – see Appendices
        ("infringementType", ctypes.c_uint8),
        # Vehicle index of the car the penalty is applied to
        ("vehicleIdx", ctypes.c_uint8),
        # Vehicle index of the other car involved
        ("otherVehicleIdx", ctypes.c_uint8),
        # Time gained, or time spent doing action in seconds
        ("time", ctypes.c_uint8),
        ("lapNum", ctypes.c_uint8),  # Lap the penalty occurred on
        ("placesGained", ctypes.c_uint8),  # Number of places gained by this
    ]


class SpeedTrap(Packet):
    _fields_ = [
        # Vehicle index of the vehicle triggering speed trap
        ("vehicleIdx", ctypes.c_uint8),
        ("speed", ctypes.c_float),  # Top speed achieved in kilometres per hour
        # Overall fastest speed in session = 1, otherwise 0
        ("isOverallFastestInSession", ctypes.c_uint8),
        # Fastest speed for driver in session = 1, otherwise 0
        ("isDriverFastestInSession", ctypes.c_uint8),
        # Vehicle index of the vehicle that is the fastest in this session
        ("fastestVehicleIdxInSession", ctypes.c_uint8),
        # Speed of the vehicle that is the fastest in this session
        ("fastestSpeedInSession", ctypes.c_float),
    ]


class StartLights(Packet):
    _fields_ = [
        ("numLights", ctypes.c_uint8),  # Number of lights showing
    ]


class DriveThroughPenaltyServed(Packet):
    _fields_ = [
        # Vehicle index of the vehicle serving drive through
        ("vehicleIdx", ctypes.c_uint8),
    ]


class StopGoPenaltyServed(Packet):
    _fields_ = [
        # Vehicle index of the vehicle serving stop go
        ("vehicleIdx", ctypes.c_uint8),
    ]


class Flashback(Packet):
    _fields_ = [
        # Frame identifier flashed back to
        ("flashbackFrameIdentifier", ctypes.c_uint32),
        # Session time flashed back to
        ("flashbackSessionTime", ctypes.c_float),
    ]


class Buttons(Packet):
    _fields_ = [
        # Bit flags specifying which buttons are being pressed currently - see appendices
        ("buttonStatus", ctypes.c_uint32),
    ]


class Overtake(Packet):
    _fields_ = [
        # Vehicle index of the vehicle overtaking
        ("overtakingVehicleIdx", ctypes.c_uint8),
        # Vehicle index of the vehicle being overtaken
        ("beingOvertakenVehicleIdx", ctypes.c_uint8),
    ]


class SafetyCar(Packet):
    _fields_ = [
        # 0 = No Safety Car, 1 = Full Safety Car, 2 = Virtual Safety Car, 3 = Formation Lap Safety Car
        ("safetyCarType", ctypes.c_uint8),
        # 0 = Deployed, 1 = Returning, 2 = Returned, 3 = Resume Race
        ("eventType", ctypes.c_uint8),
    ]


class Collision(Packet):
    _fields_ = [
        # Vehicle index of the first vehicle involved in the collision
        ("vehicle1Idx", ctypes.c_uint8),
        # Vehicle index of the second vehicle involved in the collision
        ("vehicle2Idx", ctypes.c_uint8),
    ]


class EventDataDetails(ctypes.Union, PacketMixin):
    _fields_ = [
        ("FastestLap", FastestLap),
        ("Retirement", Retirement),
        ("TeamMateInPits", TeamMateInPits),
        ("RaceWinner", RaceWinner),
        ("Penalty", Penalty),
        ("SpeedTrap", SpeedTrap),
        ("StartLights", StartLights),
        ("DriveThroughPenaltyServed", DriveThroughPenaltyServed),
        ("StopGoPenaltyServed", StopGoPenaltyServed),
        ("Flashback", Flashback),
        ("Buttons", Buttons),
        ("Overtake", Overtake),
        ("SafetyCar", SafetyCar),
        ("Collision", Collision)
    ]


class PacketEventData(Packet):
    _fields_ = [
        ("m_header", PacketHeader),  # Header
        # Event string code, see below
        ("m_eventStringCode", ctypes.c_uint8 * 4),
        # Event details - should be interpreted differently for each type
        ("m_eventDetails", EventDataDetails),
    ]
