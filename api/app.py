from fastapi import FastAPI, Request, Response
from fastapi.middleware.cors import CORSMiddleware
import edge_tts

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/{full_path:path}")
async def catch_all_get(full_path: str = ""):
    return {"status": "ok", "message": "Voice server is running"}

@app.post("/{full_path:path}")
async def catch_all_post(request: Request, full_path: str = ""):
    text = request.query_params.get("text")
    voice = request.query_params.get("voice", "ur-PK-AsadNeural")
    
    try:
        body = await request.json()
        if isinstance(body, dict):
            text = body.get("text") or body.get("input") or text
            voice = body.get("voice") or voice
    except Exception:
        pass

    if not text:
        return {"status": "ok", "message": "Server ready"}

    communicate = edge_tts.Communicate(text, voice)
    audio_stream = bytearray()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_stream.extend(chunk["data"])
    return Response(content=bytes(audio_stream), media_type="audio/mpeg")
