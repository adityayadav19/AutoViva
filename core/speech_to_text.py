import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def audio_to_text(audio_path: str) -> str:
       client = Groq(api_key=os.getenv("GROQ_API_KEY"))
       
       with open(audio_path, "rb") as file:
           transcription = client.audio.transcriptions.create(
               file=(audio_path, file.read()),
               model="whisper-large-v3",
               response_format="text"
           )
       
       return transcription