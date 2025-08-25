import ctypes
from f1_data.packet import Packet
from f1_data.header import PacketHeader


class LapData(Packet):
    _fields_ = [
        # Last lap time in milliseconds
        ("m_lastLapTimeInMS", ctypes.c_uint32),
        ("m_currentLapTimeInMS", ctypes.c_uint32),
        # Current time around the lap in milliseconds
        # Sector 1 time milliseconds part
        ("m_sector1TimeMSPart", ctypes.c_uint16),
        ("m_sector1TimeMinutesPart", ctypes.c_uint8),
        # Sector 2 time milliseconds part
        ("m_sector2TimeMSPart", ctypes.c_uint16),
        ("m_sector2TimeMinutesPart", ctypes.c_uint8),

        ("m_deltaToCarInFrontMSPart", ctypes.c_uint16),
        ("m_deltaToCarInFrontMinutesPart", ctypes.c_uint8),

        ("m_deltaToRaceLeaderMSPart", ctypes.c_uint16),
        ("m_deltaToRaceLeaderMinutesPart", ctypes.c_uint8),

        ("m_lapDistance", ctypes.c_float),
        # Distance vehicle is around current lap in metres – could
        # be negative if line hasn't been crossed yet
        ("m_totalDistance", ctypes.c_float),
        # Total distance travelled in session in metres – could
        # be negative if line hasn't been crossed yet
        # Delta in seconds for safety car
        ("m_safetyCarDelta", ctypes.c_float),
        ("m_carPosition", ctypes.c_uint8),  # Car race position
        ("m_currentLapNum", ctypes.c_uint8),  # Current lap number
        # 0 = none, 1 = pitting, 2 = in pit area
        ("m_pitStatus", ctypes.c_uint8),
        # Number of pit stops taken in this race
        ("m_numPitStops", ctypes.c_uint8),
        ("m_sector", ctypes.c_uint8),  # 0 = sector1, 1 = sector2, 2 = sector3
        ("m_currentLapInvalid", ctypes.c_uint8),
        # Current lap invalid - 0 = valid, 1 = invalid
        ("m_penalties", ctypes.c_uint8),
        # Accumulated time penalties in seconds to be added
        # Accumulated number of warnings issued
        ("m_totalWarnings", ctypes.c_uint8),
        ("m_cornerCuttingWarnings", ctypes.c_uint8),
        ("m_numUnservedDriveThroughPens", ctypes.c_uint8),
        # Num drive through pens left to serve
        ("m_numUnservedStopGoPens", ctypes.c_uint8),
        # Num stop go pens left to serve
        ("m_gridPosition", ctypes.c_uint8),
        # Grid position the vehicle started the race in
        ("m_driverStatus", ctypes.c_uint8),
        # Status of driver - 0 = in garage, 1 = flying lap
        # 2 = in lap, 3 = out lap, 4 = on track
        ("m_resultStatus", ctypes.c_uint8),
        # Result status - 0 = invalid, 1 = inactive, 2 = active
        # 3 = finished, 4 = didnotfinish, 5 = disqualified
        # 6 = not classified, 7 = retired
        ("m_pitLaneTimerActive", ctypes.c_uint8),
        # Pit lane timing, 0 = inactive, 1 = active
        ("m_pitLaneTimeInLaneInMS", ctypes.c_uint16),
        # If active, the current time spent in the pit lane in ms
        ("m_pitStopTimerInMS", ctypes.c_uint16),
        # Time of the actual pit stop in ms
        ("m_pitStopShouldServePen", ctypes.c_uint8),
        # Whether the car should serve a penalty at this stop
        ("m_speedTrapFastestSpeed", ctypes.c_float),
        ("m_speedTrapFastestLap", ctypes.c_uint8),
    ]


class PacketLapData(Packet):
    _fields_ = [
        ("m_header", PacketHeader),  # Header
        ("m_lapData", LapData * 22),  # Lap data for all cars on track
        ("m_timeTrialPBCarIdx", ctypes.c_uint8),
        ("m_timeTrialRivalCarIdx", ctypes.c_uint8),
    ]
