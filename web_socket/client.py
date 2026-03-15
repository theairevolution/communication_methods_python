import websocket

ws = websocket.WebSocket()
ws.connect("ws://localhost:8002/ws")

ws.send("hi from the client")
print(ws.recv())