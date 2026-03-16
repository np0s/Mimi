import asyncio
import websockets

clients = set()
async def handler(websocket):
    clients.add(websocket)
    try:
        async for message in websocket:
            print(f"Received message: {message}")
            await asyncio.wait([client.send(message) for client in clients if client!=websocket])
    finally:
        clients.remove(websocket)
async def main():
    async with websockets.serve(handler, "localhost", 6767):
        print("WebSocket server started on ws://localhost:6767")
        await asyncio.Future()
asyncio.run(main())
