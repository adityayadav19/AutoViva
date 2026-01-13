from pypdf import PdfReader
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import shutil
import os
from dotenv import load_dotenv
load_dotenv()
import sys
from pathlib import Path
from uuid import uuid4

sys.path.append(str(Path(__file__).resolve().parent))

from viva_manager import VivaManager
from core.speech_to_text import audio_to_text

app = FastAPI()
viva = VivaManager()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


FRONTEND_DIR = "frontend"
os.makedirs(FRONTEND_DIR, exist_ok=True)


app.mount("/static", StaticFiles(directory=FRONTEND_DIR), name="static")

@app.get("/")
async def read_root():
    """Serve the main HTML page"""
    return FileResponse(f"{FRONTEND_DIR}/index.html")

@app.post("/start-viva")
async def start_viva(file: UploadFile = File(...)):
    file_path = f"{UPLOAD_DIR}/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    
    syllabus = ""

    if file.filename.endswith(".pdf"):
        reader = PdfReader(file_path)
        for page in reader.pages:
            syllabus += page.extract_text() + "\n"

    else:  
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            syllabus = f.read()

    if not syllabus.strip():
        return {"error": "Empty resume text"}

    viva_id, question = viva.start_viva(syllabus)

    return {
        "viva_id": viva_id,
        "question": question
    }



@app.post("/submit-answer")
async def submit_answer(viva_id: str, audio: UploadFile = File(...)):
    unique_name = f"{uuid4()}.webm"
    audio_path = f"{UPLOAD_DIR}/{unique_name}"

    with open(audio_path, "wb") as buffer:
        shutil.copyfileobj(audio.file, buffer)

    answer_text = audio_to_text(audio_path)

    result = viva.submit_answer(viva_id, answer_text)
    evaluation = result.get("evaluation", {})

    
    accuracy = float(evaluation.get("accuracy", 0))
    depth = float(evaluation.get("depth", 0))
    clarity = float(evaluation.get("clarity", 0))
    confidence = float(evaluation.get("confidence", 0))
    feedback = evaluation.get("remarks", "")

    overall = round((accuracy + depth + clarity + confidence) / 4, 2)

    return {
        "answer_text": answer_text,
        "score": overall,
        "feedback": feedback,
        "next_question": result.get("next_question")
    }


@app.post("/end-viva")
def end_viva(viva_id: str):
    report = viva.end_viva(viva_id)
    return {
        "viva_id": viva_id,
        "final_report": report
    }