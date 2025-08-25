from .motion import PacketMotionData
from .session import PacketSessionData
from .lap_data import PacketLapData
from .event import PacketEventData
from .participant import PacketParticipantsData
from .car_setup import PacketCarSetupData
from .car_telemetry import PacketCarTelemetryData
from .car_status import PacketCarStatusData
from .final_classification import PacketFinalClassificationData
from .lobby_info import PacketLobbyInfoData
from .car_damage import PacketCarDamageData
from .session_history import PacketSessionHistoryData
from .tyre_sets import PacketTyreSetsData
from .motion_ex import PacketMotionExData
from .time_trial import PacketTimeTrialData


HEADER_FIELD_TO_PACKET_TYPE = {
    0: PacketMotionData,
    1: PacketSessionData,
    2: PacketLapData,
    3: PacketEventData,
    4: PacketParticipantsData,
    5: PacketCarSetupData,
    6: PacketCarTelemetryData,
    7: PacketCarStatusData,
    8: PacketFinalClassificationData,
    9: PacketLobbyInfoData,
    10: PacketCarDamageData,
    11: PacketSessionHistoryData,
    12: PacketTyreSetsData,
    13: PacketMotionExData,
    14: PacketTimeTrialData
}

PACKETS = {
    'motion': 'motion',
    'session': 'session',
    'lapData': 'lapData',
    'event': 'event',
    'participants': 'participants',
    'carSetups': 'carSetups',
    'carTelemetry': 'carTelemetry',
    'carStatus': 'carStatus',
    'finalClassification': 'finalClassification',
    'lobbyInfo': 'lobbyInfo',
    'carDamage': 'carDamage',
    'sessionHistory': 'sessionHistory',
    'tyreSets': 'tyreSets',
    'motionEx': 'motionEx',
    'timeTrial': 'timeTrial',
}
