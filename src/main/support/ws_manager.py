from uuid import UUID

from fastapi import WebSocket


class WSManager:
    def __init__(self) -> None:
        self._connections: dict[UUID, set[WebSocket]] = {}

    async def connect(self, company_id: UUID, ws: WebSocket) -> None:
        await ws.accept()
        self._connections.setdefault(company_id, set()).add(ws)

    def disconnect(self, company_id: UUID, ws: WebSocket) -> None:
        self._connections.get(company_id, set()).discard(ws)

    async def broadcast(self, company_id: UUID, data: dict) -> None:
        connections = self._connections.get(company_id, set())
        dead = set()
        for ws in connections:
            try:
                await ws.send_json(data)
            except Exception:
                dead.add(ws)
        connections -= dead


ws_manager = WSManager()
