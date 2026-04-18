from fastapi import FastAPI
from routes.generate import router as generate_router

app = FastAPI()

app.include_router(generate_router, prefix="/api")

@app.get("/")
def root():
    return {"message": "Healthcare GenAI API running with Gemini 🚀"}