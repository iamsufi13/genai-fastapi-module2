from fastapi import FastAPI
from app.api import router

app = FastAPI(title="GenAI FastAPI App")

app.include_router(router)
