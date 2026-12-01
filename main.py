from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config import settings
from routers.chat import router as chat_router
from routers.students import router as students_router
app = FastAPI(title=settings.app_name)
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
app.include_router(chat_router)
app.include_router(students_router)
@app.get("/")
async def home():
    return {"message": "FastAPI server is running"}
