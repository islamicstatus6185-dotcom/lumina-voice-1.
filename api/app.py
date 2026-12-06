from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
import edge_tts
import asyncio

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"status": "ok"}

@app.post("/synthesize")
async def synthesize(text: str, voice: str = "ur-PK-AsadNeural"):
    communicate = edge_tts.Communicate(text, voice)
    audio_stream = bytearray()
    async for chunk in communicate.stream():
        if chunk["type"] == "audio":
            audio_stream.extend(chunk["data"])
    return Response(content=bytes(audio_stream), media_type="audio/mpeg")
