from websocket import create_connection

try:
    ws = create_connection("ws://127.0.0.1:8000/ws")

    print("✅ Connected!")

    ws.send("Hello Backend")

    ws.close()

except Exception as e:
    print(e)