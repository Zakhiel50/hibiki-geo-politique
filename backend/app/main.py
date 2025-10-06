from fastapi import FastAPI, WebSocket
from app.routers import translate  # si tu as déjà ton routeur REST

app = FastAPI()

# inclusion des routes REST
app.include_router(translate.router)

# Endpoint WebSocket
@app.websocket("/translate/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    try:
        while True:
            data = await websocket.receive_text()
            print(f"Reçu du client: {data}")
            await websocket.send_text(f"Echo: {data}")
    except Exception as e:
        print("⚡ Connexion WS fermée:", e)
