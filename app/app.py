import asyncio
import threading
import os

from fastapi import FastAPI
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from client.funasr_wss_server import main as funasr_server_run
from utils.chat_message import chat_start

app = FastAPI()

# 挂载静态文件目录
static_file_abspath = os.path.join(os.path.dirname(os.path.dirname(__file__)), "static")
app.mount("/assets", StaticFiles(directory=static_file_abspath + "/assets"), name="assets")
app.mount("/static", StaticFiles(directory=static_file_abspath), name="static")

# 允许所有来源访问
origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=origins,
    allow_headers=origins,
)


def run_task_in_thread():
    asyncio.run(funasr_server_run())


@app.on_event("startup")
async def root():
    threading.Thread(target=run_task_in_thread, daemon=True).start()


@app.get("/", response_class=HTMLResponse)
async def read_root():
    return FileResponse(f"{static_file_abspath}/index.html")


@app.get("/api/v1/chat-message")
async def start(query: str):
    return StreamingResponse(
        chat_start(query=query),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",  # 禁用缓存
            "Connection": "keep-alive",  # 保持连接
            "X-Accel-Buffering": "no"  # 禁用代理缓冲
        }
    )


# @app.websocket("/ws")
# async def websocket_endpoint(websocket: WebSocket):
#     await websocket.accept()
    # while True:
    #     message = await websocket.receive_bytes()
    #     # print(f"Received message: {message}")
    #
    #     res = await generate(message)
    #     print(res)
    #     await websocket.send_text(f"Message received: {res}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)
