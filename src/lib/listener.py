import socket
import pprint
from f1_data.header import PacketHeader
from f1_data._HEADER_TYPE_ import HEADER_FIELD_TO_PACKET_TYPE

pp = pprint.PrettyPrinter()


class Listener:
    def __init__(self, port=20777, adress="127.0.0.1", redirect=0, redirect_port=20777):
        self.port = port
        self.socket = socket.socket(
            family=socket.AF_INET, type=socket.SOCK_DGRAM)
        self.socket.bind(('', port))
        self.socket.setblocking(0)
        self.address = adress
        self.redirect = redirect
        self.redirect_port = redirect_port

    def reset(self):
        self.socket = socket.socket(
            family=socket.AF_INET, type=socket.SOCK_DGRAM)
        self.socket.bind(('', self.port))
        self.socket.setblocking(0)

    def get(self, packet=None):
        if packet is None:
            try:
                packet = self.socket.recv(2048)
                if self.redirect == 1:
                    self.socket.sendto(
                        packet, (self.address, self.redirect_port))
            except ConnectionResetError:  # Thrown when redirecting on a localhost port that is not ready to read the datas
                return None
            except:
                return None

        header = PacketHeader.from_buffer_copy(packet)
        return header, HEADER_FIELD_TO_PACKET_TYPE[header.m_packetId].from_buffer_copy(packet)

    def __str__(self) -> str:
        return str(self.__dict__)

    def __repr__(self) -> str:
        return str(self.__dict__)
