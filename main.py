# main.py
import asyncio

from fastapi import FastAPI, WebSocket
from fastapi.middleware.cors import CORSMiddleware

from converter import convert_csv_to_frontend_json

app = FastAPI()

# 프론트와 백엔드 포트가 다를 때 CORS 허용
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 개발용. 배포 시에는 프론트 주소만 넣는 게 좋음
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

CSV_PATH = "actor_expression.csv"
FPS = 30


@app.get("/api/actor-emotions")
def get_actor_emotions():
    """
    CSV 전체를 프론트용 JSON 배열로 변환해서 한 번에 전달
    """
    data = convert_csv_to_frontend_json(CSV_PATH, fps=FPS)
    return data


@app.websocket("/ws/actor-emotions")
async def websocket_actor_emotions(websocket: WebSocket):
    """
    CSV 데이터를 3프레임 간격처럼 실시간으로 하나씩 전달
    30fps 기준 3프레임 = 약 0.1초
    """
    await websocket.accept()

    data = convert_csv_to_frontend_json(CSV_PATH, fps=FPS)

    try:
        for payload in data:
            await websocket.send_json(payload)
            await asyncio.sleep(0.1)

        await websocket.close()

    except Exception:
        await websocket.close()