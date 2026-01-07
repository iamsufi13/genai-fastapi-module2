from fastapi import FastAPI
from app.api import router

app = FastAPI(title="GenAI Module App")

app.include_router(router)
