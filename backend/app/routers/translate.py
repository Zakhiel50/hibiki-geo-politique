from fastapi import APIRouter, WebSocket, WebSocketDisconnect, UploadFile, File, Response
from fastapi.responses import FileResponse

from ..schemas import TranslateRequest, TranslateResponse
from ..services.translator import translate_text, translate_audio_file_with_moshi


router = APIRouter(prefix="/translate", tags=["translate"])


@router.post("/text", response_model=TranslateResponse)
async def translate_text_endpoint(payload: TranslateRequest) -> TranslateResponse:
    translated, latency_ms = await translate_text(payload.text, payload.source_lang, payload.target_lang)
    return TranslateResponse(translated_text=translated, latency_ms=latency_ms)


@router.websocket("/ws")
async def websocket_translate(ws: WebSocket) -> None:
    await ws.accept()
    try:
        while True:
            data = await ws.receive_json()
            text = data.get("text", "")
            source = data.get("source_lang", "auto")
            target = data.get("target_lang", "en")
            translated, latency_ms = await translate_text(text, source, target)
            await ws.send_json({
                "translated_text": translated,
                "latency_ms": latency_ms,
            })
    except WebSocketDisconnect:
        return


@router.post("/audio")
async def translate_audio(file: UploadFile = File(...)) -> Response:
    # Sauvegarder en temp le fichier reçu
    import tempfile
    from pathlib import Path
    import shutil

    suffix = Path(file.filename or "audio").suffix or ".wav"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        shutil.copyfileobj(file.file, tmp)
        tmp_path = Path(tmp.name)

    out_path = translate_audio_file_with_moshi(tmp_path)
    return FileResponse(path=str(out_path), media_type="audio/wav", filename="translated.wav")


