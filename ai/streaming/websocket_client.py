import asyncio
import json
import threading
import websockets


class WebSocketClient:

    def __init__(self):

        self.uri = "ws://127.0.0.1:8000/ws"

        self.loop = asyncio.new_event_loop()

        self.websocket = None

        threading.Thread(
            target=self.start_loop,
            daemon=True
        ).start()

    def start_loop(self):

        asyncio.set_event_loop(self.loop)

        self.loop.run_forever()

    async def connect(self):

        if self.websocket is None:

            self.websocket = await websockets.connect(self.uri)

            print("✅ Connected to Backend")

    async def _send(self, data):

        try:

            await self.connect()

            await self.websocket.send(json.dumps(data))

        except Exception:

            self.websocket = None

    def send(self, data):

        asyncio.run_coroutine_threadsafe(
            self._send(data),
            self.loop
        )