from uuid import UUID

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from src.main.support.ws_manager import ws_manager

router = APIRouter(tags=["websocket"])


@router.websocket("/ws/companies/{company_id}")
async def company_ws(company_id: UUID, ws: WebSocket) -> None:
    await ws_manager.connect(company_id, ws)
    try:
        while True:
            await ws.receive_text()  # 연결 유지
    except WebSocketDisconnect:
        ws_manager.disconnect(company_id, ws)
