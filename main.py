from fastapi import FastAPI
from app.routes.study_routes import router

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "AI Study Buddy Backend Running 🚀"}

app.include_router(router)