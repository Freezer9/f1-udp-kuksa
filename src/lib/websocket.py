import websockets
import asyncio
import json
import time
from queue import Queue, Empty


class F1WebSocketServer:
    def __init__(self, host='localhost', port=8765, max_queue_size=100):
        self.host = host
        self.port = port
        self.clients = set()
        self.data_queue = Queue(maxsize=max_queue_size)
        self.max_queue_size = max_queue_size

    async def handler(self, websocket):
        """Handle new WebSocket connections"""
        self.clients.add(websocket)
        print(f"Client connected. Total: {len(self.clients)}")

        try:
            await websocket.wait_closed()
        finally:
            self.clients.discard(websocket)
            print(f"Client disconnected. Total: {len(self.clients)}")

    async def broadcast_data(self):
        """Broadcast data to all connected clients every few milliseconds"""
        while True:
            try:
                if not self.data_queue.empty() and self.clients:
                    data = self.data_queue.get()

                    message = json.dumps({
                        "type": data["type"],
                        "ts": int(time.time() * 1000),
                        "data": data["data"]
                    }, default=str)

                    # Send to all clients
                    disconnected_clients = set()
                    for client in self.clients:
                        try:
                            await client.send(message)
                        except websockets.exceptions.ConnectionClosed:
                            disconnected_clients.add(client)
                        except Exception as e:
                            disconnected_clients.add(client)

                    # Remove disconnected clients
                    self.clients -= disconnected_clients

                    self.data_queue.task_done()
            except Empty:
                await asyncio.sleep(0.001)
            except Exception as e:
                print(f"Broadcast error: {e}")
                await asyncio.sleep(0.001)

            await asyncio.sleep(0.001)  # 1 millisecond interval

    def add_data(self, packet_type, packet_data):
        """Add data to be broadcast"""
        try:
            # Try to add data (non-blocking)
            self.data_queue.put_nowait({
                "type": packet_type,
                "data": packet_data
            })
        except:
            # Queue is full, drop this message
            print(f"Queue full, dropping {packet_type} packet")

    async def start(self):
        """Start the WebSocket server"""
        print(f"WebSocket server started on ws://{self.host}:{self.port}")

        # Start WebSocket server and data broadcaster
        server = websockets.serve(self.handler, self.host, self.port)

        await asyncio.gather(
            server,
            self.broadcast_data()
        )
