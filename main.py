from fastapi import FastAPI
from typing import Literal, Optional
from pydantic import BaseModel
from fastapi.responses import FileResponse


app = FastAPI(title="tradutor de codigo morse")

MORSE_DICT = {
     ".-": "A",  "-...": "B", "-.-.": "C", "-..": "D", ".": "E",
    "..-.": "F", "--.": "G", "....": "H", "..": "I", ".---": "J",
    "-.-": "K", ".-..": "L", "--": "M", "-.": "N", "---": "O",
    ".--.": "P", "--.-": "Q", ".-.": "R", "...": "S", "-": "T",
    "..-": "U", "...-": "V", ".--": "W", "-..-": "X", "-.--": "Y",
    "--..": "Z", "-----": "0", ".----": "1", "..---": "2",
    "...--": "3", "....-": "4", ".....": "5", "-....": "6",
    "--...": "7", "---..": "8", "----.": "9"
}

buffers: dict[str, str] = {}

class MorsePayLoad(BaseModel):
    device_id : str
    type : Literal["letter", "space"]
    morse : Optional[str] = ""


@app.get("/status")
def status():
    return {"status": "online"}

@app.get("/traduzir/{code}")
def traduzir(code: str):
    code = code.strip()
    translated_char = MORSE_DICT.get(code, "?")
    return {"translated": translated_char}

@app.post("/morse")
def morse(payload: MorsePayLoad):
    dev_id = payload.device_id

    if dev_id not in buffers:
        buffers[dev_id] = ""
    
    if payload.type == "letter":
        translated_char = MORSE_DICT.get((payload.morse or "").strip(), "?")
        buffers[dev_id] += translated_char
        return {"letra": translated_char, "current_buffer": buffers[dev_id]}
    
    elif payload.type == "space":
        if not buffers[dev_id].endswith(" "):
            buffers[dev_id] += " "
        return {"current_buffer": buffers[dev_id]}
    
@app.get("/message")
def get_message():
    return {"recebendo": buffers}

@app.get("/")
def home():
    return FileResponse("index.html")