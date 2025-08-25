import ctypes
from f1_data.packet import Packet
from f1_data.header import PacketHeader


class MarshalZone(Packet):
    _fields_ = [
        # Fraction (0..1) of way through the lap the marshal zone starts
        ("m_zoneStart", ctypes.c_float),
        # -1 = invalid/unknown, 0 = none, 1 = green, 2 = blue, 3 = yellow
        ("m_zoneFlag", ctypes.c_int8),
    ]


class WeatherForecastSample(Packet):
    _fields_ = [
        # 0 = unknown, see appendix
        ("m_sessionType", ctypes.c_uint8),
        # Time in minutes the forecast is for
        ("m_timeOffset", ctypes.c_uint8),
        # Weather - 0 = clear, 1 = light cloud, 2 = overcast, 3 = light rain, 4 = heavy rain, 5 = storm
        ("m_weather", ctypes.c_uint8),
        # Track temp. in degrees Celsius
        ("m_trackTemperature", ctypes.c_int8),
        # Track temp. change – 0 = up, 1 = down, 2 = no change
        ("m_trackTemperatureChange", ctypes.c_int8),
        # Air temp. in degrees celsius
        ("m_airTemperature", ctypes.c_int8),
        # Air temp. change – 0 = up, 1 = down, 2 = no change
        ("m_airTemperatureChange", ctypes.c_int8),
        ("m_rainPercentage", ctypes.c_uint8),         # Rain percentage (0-100)
    ]


class PacketSessionData(Packet):
    _fields_ = [
        ("m_header", PacketHeader),                       # Header
        # Weather - 0 = clear, 1 = light cloud, 2 = overcast, 3 = light rain, 4 = heavy rain, 5 = storm
        ("m_weather", ctypes.c_uint8),
        # Track temp. in degrees celsius
        ("m_trackTemperature", ctypes.c_int8),
        # Air temp. in degrees celsius
        ("m_airTemperature", ctypes.c_int8),
        # Total number of laps in this race
        ("m_totalLaps", ctypes.c_uint8),
        # Track length in metres
        ("m_trackLength", ctypes.c_uint16),
        # 0 = unknown, see appendix
        ("m_sessionType", ctypes.c_uint8),
        # -1 for unknown, see appendix
        ("m_trackId", ctypes.c_int8),
        # Formula, 0 = F1 Modern, 1 = F1 Classic, 2 = F2, 3 = F1 Generic, 4 = Beta, 6 = Esports, 8 = F1 World, 9 = F1 Elimination
        ("m_formula", ctypes.c_uint8),
        # Time left in session in seconds
        ("m_sessionTimeLeft", ctypes.c_uint16),
        # Session duration in seconds
        ("m_sessionDuration", ctypes.c_uint16),
        # Pit speed limit in kilometres per hour
        ("m_pitSpeedLimit", ctypes.c_uint8),
        # Whether the game is paused – network game only
        ("m_gamePaused", ctypes.c_uint8),
        # Whether the player is spectating
        ("m_isSpectating", ctypes.c_uint8),
        # Index of the car being spectated
        ("m_spectatorCarIndex", ctypes.c_uint8),
        # SLI Pro support, 0 = inactive, 1 = active
        ("m_sliProNativeSupport", ctypes.c_uint8),
        # Number of marshal zones to follow
        ("m_numMarshalZones", ctypes.c_uint8),
        # List of marshal zones – max 21
        ("m_marshalZones", MarshalZone * 21),
        # 0 = no safety car, 1 = full, 2 = virtual, 3 = formation lap
        ("m_safetyCarStatus", ctypes.c_uint8),
        # 0 = offline, 1 = online
        ("m_networkGame", ctypes.c_uint8),
        # Number of weather samples to follow
        ("m_numWeatherForecastSamples", ctypes.c_uint8),
        # Array of weather forecast samples
        ("m_weatherForecastSamples", WeatherForecastSample * 64),
        # 0 = Perfect, 1 = Approximate
        ("m_forecastAccuracy", ctypes.c_uint8),
        # AI Difficulty rating – 0-110
        ("m_aiDifficulty", ctypes.c_uint8),
        # Identifier for season - persists across saves
        ("m_seasonLinkIdentifier", ctypes.c_uint32),
        # Identifier for weekend - persists across saves
        ("m_weekendLinkIdentifier", ctypes.c_uint32),
        # Identifier for session - persists across saves
        ("m_sessionLinkIdentifier", ctypes.c_uint32),
        # Ideal lap to pit on for current strategy (player)
        ("m_pitStopWindowIdealLap", ctypes.c_uint8),
        # Latest lap to pit on for current strategy (player)
        ("m_pitStopWindowLatestLap", ctypes.c_uint8),
        # Predicted position to rejoin at (player)
        ("m_pitStopRejoinPosition", ctypes.c_uint8),
        ("m_steeringAssist", ctypes.c_uint8),             # 0 = off, 1 = on
        # 0 = off, 1 = low, 2 = medium, 3 = high
        ("m_brakingAssist", ctypes.c_uint8),
        # 1 = manual, 2 = manual & suggested gear, 3 = auto
        ("m_gearboxAssist", ctypes.c_uint8),
        ("m_pitAssist", ctypes.c_uint8),                  # 0 = off, 1 = on
        ("m_pitReleaseAssist", ctypes.c_uint8),           # 0 = off, 1 = on
        ("m_ERSAssist", ctypes.c_uint8),                  # 0 = off, 1 = on
        ("m_DRSAssist", ctypes.c_uint8),                  # 0 = off, 1 = on
        # 0 = off, 1 = corners only, 2 = full
        ("m_dynamicRacingLine", ctypes.c_uint8),
        ("m_dynamicRacingLineType", ctypes.c_uint8),      # 0 = 2D, 1 = 3D
        # Game mode id - see appendix
        ("m_gameMode", ctypes.c_uint8),
        # Ruleset - see appendix
        ("m_ruleSet", ctypes.c_uint8),
        # Local time of day - minutes since midnight
        ("m_timeOfDay", ctypes.c_uint32),
        # 0 = None, 2 = Very Short, 3 = Short, 4 = Medium, 5 = Medium Long, 6 = Long, 7 = Full
        ("m_sessionLength", ctypes.c_uint8),
        ("m_speedUnitsLeadPlayer", ctypes.c_uint8),       # 0 = MPH, 1 = KPH
        # 0 = Celsius, 1 = Fahrenheit
        ("m_temperatureUnitsLeadPlayer", ctypes.c_uint8),
        ("m_speedUnitsSecondaryPlayer", ctypes.c_uint8),  # 0 = MPH, 1 = KPH
        # 0 = Celsius, 1 = Fahrenheit
        ("m_temperatureUnitsSecondaryPlayer", ctypes.c_uint8),
        # Number of safety cars called during session
        ("m_numSafetyCarPeriods", ctypes.c_uint8),
        # Number of virtual safety cars called
        ("m_numVirtualSafetyCarPeriods", ctypes.c_uint8),
        # Number of red flags called during session
        ("m_numRedFlagPeriods", ctypes.c_uint8),
        ("m_equalCarPerformance", ctypes.c_uint8),        # 0 = Off, 1 = On
        # 0 = None, 1 = Flashbacks, 2 = Auto-recovery
        ("m_recoveryMode", ctypes.c_uint8),
        # 0 = Low, 1 = Medium, 2 = High, 3 = Unlimited
        ("m_flashbackLimit", ctypes.c_uint8),
        # 0 = Simplified, 1 = Realistic
        ("m_surfaceType", ctypes.c_uint8),
        ("m_lowFuelMode", ctypes.c_uint8),                # 0 = Easy, 1 = Hard
        # 0 = Manual, 1 = Assisted
        ("m_raceStarts", ctypes.c_uint8),
        # 0 = Surface only, 1 = Surface & Carcass
        ("m_tyreTemperature", ctypes.c_uint8),
        ("m_pitLaneTyreSim", ctypes.c_uint8),             # 0 = On, 1 = Off
        # 0 = Off, 1 = Reduced, 2 = Standard, 3 = Simulation
        ("m_carDamage", ctypes.c_uint8),
        # 0 = Reduced, 1 = Standard, 2 = Simulation
        ("m_carDamageRate", ctypes.c_uint8),
        # 0 = Off, 1 = Player-to-Player Off, 2 = On
        ("m_collisions", ctypes.c_uint8),
        # 0 = Disabled, 1 = Enabled
        ("m_collisionsOffForFirstLapOnly", ctypes.c_uint8),
        # 0 = On, 1 = Off (Multiplayer)
        ("m_mpUnsafePitRelease", ctypes.c_uint8),
        # 0 = Disabled, 1 = Enabled (Multiplayer)
        ("m_mpOffForGriefing", ctypes.c_uint8),
        ("m_cornerCuttingStringency", ctypes.c_uint8),    # 0 = Regular, 1 = Strict
        ("m_parcFermeRules", ctypes.c_uint8),             # 0 = Off, 1 = On
        # 0 = Automatic, 1 = Broadcast, 2 = Immersive
        ("m_pitStopExperience", ctypes.c_uint8),
        # 0 = Off, 1 = Reduced, 2 = Standard, 3 = Increased
        ("m_safetyCar", ctypes.c_uint8),
        # 0 = Broadcast, 1 = Immersive
        ("m_safetyCarExperience", ctypes.c_uint8),
        ("m_formationLap", ctypes.c_uint8),               # 0 = Off, 1 = On
        # 0 = Broadcast, 1 = Immersive
        ("m_formationLapExperience", ctypes.c_uint8),
        # 0 = Off, 1 = Reduced, 2 = Standard, 3 = Increased
        ("m_redFlags", ctypes.c_uint8),
        ("m_affectsLicenceLevelSolo", ctypes.c_uint8),    # 0 = Off, 1 = On
        ("m_affectsLicenceLevelMP", ctypes.c_uint8),      # 0 = Off, 1 = On
        # Number of session in following array
        ("m_numSessionsInWeekend", ctypes.c_uint8),
        # List of session types to show weekend structure
        ("m_weekendStructure", ctypes.c_uint8 * 12),
        # Distance in m around track where sector 2 starts
        ("m_sector2LapDistanceStart", ctypes.c_float),
        # Distance in m around track where sector 3 starts
        ("m_sector3LapDistanceStart", ctypes.c_float),
    ]
