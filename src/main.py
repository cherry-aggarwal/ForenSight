from fastapi import FastAPI
from src.api.routes import router

app = FastAPI(title="UFDR AI Analysis")

# include API routes
app.include_router(router)

@app.get("/")
def root():
    return {"message": "UFDR AI Forensic Backend is running 🚀"}
