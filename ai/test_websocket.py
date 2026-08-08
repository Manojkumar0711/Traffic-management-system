import asyncio
from streaming.websocket_client import WebSocketClient

client = WebSocketClient()


async def main():

    await client.send({"message": "Message 1"})

    await asyncio.sleep(2)

    await client.send({"message": "Message 2"})

    await asyncio.sleep(2)

    await client.send({"message": "Message 3"})


asyncio.run(main())