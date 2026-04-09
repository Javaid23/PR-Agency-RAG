from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.chat import router as chat_router
from routes.profiles import router as profiles_router

app = FastAPI(title="PR Agency RAG API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"] ,
    allow_headers=["*"],
)

app.include_router(chat_router)
app.include_router(profiles_router)

@app.get("/")
async def root():
    return {"status": "ok"}
