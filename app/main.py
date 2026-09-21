from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title = 'Voicehub API',
    description = 'Микросервис голосового управления домиком',
    version = '0.1.0'
)

class CommandRequest(BaseModel):
    text:str

@app.get("/health")
def health_check():
    """Эндпоинт для проверки жизни сервиса (нужен для Docker/K8s)."""
    return {"status": "ok", "service": "VoiceHub"}

@app.get("/api/v1/command")
def process_voice_command(reauest: CommandRequest):
    """
    Принимает распознанный текст и превращает его в действие.
    Пока это заглушку - надо написать логику в спринте 2.
    """
    #TODO: Передать в NLP-модуль
    return {
        "received": request.text,
        "intent": "unknow",
        "action": "none",
        "message": "NLP module is not imp;emented yet"
    }