from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import summary

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(summary.router, prefix="/api")

@app.get("/")
def home():
    return {"message":"AI Notes Summarize API is running!"}
