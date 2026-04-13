"""
Decentralized Mesh Networking Singleton
Maintains WebSocket connections for P2P edge syncing.
Generates HMAC-SHA256 signatures for broadcasted alerts.
"""
import hmac
import hashlib
import json
from typing import List
from fastapi import WebSocket
from app.config import settings

class MeshNetwork:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket, node_id: str):
        await websocket.accept()
        self.active_connections.append(websocket)
        # Send a welcome message signed with HMAC
        welcome_payload = {"type": "WELCOME", "node": node_id, "message": "Connected to mesh."}
        welcome_payload["signature"] = self._sign(welcome_payload)
        await websocket.send_text(json.dumps(welcome_payload))

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast_flag_change(self, location_id: str, old: str, new: str, score: float) -> tuple[int, int]:
        """
        Broadcasts a FLAG_CHANGE_ALERT.
        Returns (delivered, failed).
        """
        payload = {
            "type": "FLAG_CHANGE_ALERT",
            "location_id": location_id,
            "old_flag": old,
            "new_flag": new,
            "risk_score": score,
            "urgent": new == "RED"
        }
        payload["signature"] = self._sign(payload)
        
        delivered = 0
        failed = 0
        message = json.dumps(payload)
        
        # Avoid list modification during iteration
        for conn in list(self.active_connections):
            try:
                await conn.send_text(message)
                delivered += 1
            except Exception:
                failed += 1
                self.disconnect(conn)
        
        return delivered, failed

    def _sign(self, payload: dict) -> str:
        """Create HMAC-SHA256 signature from JSON dump (excluding signature)."""
        # copy to ensure signature isn't hashed
        safe_payload = {k: v for k, v in payload.items() if k != "signature"}
        # serialize deterministicly
        message_str = json.dumps(safe_payload, sort_keys=True)
        return hmac.new(
            settings.MESH_SECRET_KEY.encode(),
            message_str.encode(),
            hashlib.sha256
        ).hexdigest()

# Singleton instance
mesh_network = MeshNetwork()
