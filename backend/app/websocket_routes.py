from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.websocket_manager import manager

router = APIRouter()


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await manager.connect(websocket)

    print("✅ Dashboard Connected")

    try:

        while True:

            message = await websocket.receive_text()

            print("Analytics Received:", message)

            # Send analytics to all connected React clients
            await manager.broadcast(message)

    except WebSocketDisconnect:

        print("❌ Dashboard Disconnected")

        manager.disconnect(websocket)