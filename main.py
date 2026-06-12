from fastapi import FastAPI
from app.controllers.item_controller import router as item_router

app = FastAPI(title="Cool Project API", version="1.0.0")

app.include_router(item_router)

@app.get("/")
def root():
    return {"message": "Welcome to the Cool Project API!"}
