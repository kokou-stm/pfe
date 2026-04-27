from fastapi import FastAPI, WebSocket
import json
import uvicorn

app = FastAPI()

@app.websocket("/ws")
async def server(websocket: WebSocket):
    await websocket.accept()
    
    while True: 
        try:
            data = await websocket.receive_json()
            print(f"\n--- Données Fitbit ---")
            print(json.dumps(data, indent=2))
        except Exception as e:
            print(f"Client déconnecté : {e}")
            break

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8081)