from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.services.mesh_network import mesh_network

router = APIRouter()

@router.websocket("/sync")
async def mesh_sync(websocket: WebSocket, node_id: str = "unknown"):
    """
    WebSocket endpoint for peer nodes to connect to the mesh gossip network.
    """
    await mesh_network.connect(websocket, node_id)
    try:
        while True:
            # Keep connection open. Could handle incoming peer gossip here later.
            data = await websocket.receive_text()
    except WebSocketDisconnect:
        mesh_network.disconnect(websocket)
