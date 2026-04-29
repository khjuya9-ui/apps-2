from fastapi import FastAPI
from dotenv import load_dotenv
import os

# Load file .env
load_dotenv()

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "message": "API berjalan. Cek /api untuk lihat variabel env."
    }

@app.get("/api")
def read_env():
    # Ambil variabel dari .env
    return {
        "APP_NAME": os.getenv("APP_NAME"),
        "APP_VERSION": os.getenv("APP_VERSION"),
        "SECRET_KEY": os.getenv("SECRET_KEY")
    }