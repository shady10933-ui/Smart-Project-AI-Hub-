from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import projects, uploads, chatbot

app = FastAPI(title='Smart Project AI Hub - Backend Minimal')
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_methods=['*'], allow_headers=['*'])

app.include_router(projects.router, prefix='/api/projects')
app.include_router(uploads.router, prefix='/api/uploads')
app.include_router(chatbot.router, prefix='/api/chat')
