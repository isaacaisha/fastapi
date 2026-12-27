# /home/siisi-site/fastapi/app/main.py

import uvicorn
import os
import secrets
from fastapi import FastAPI, status
from fastapi.middleware.cors import CORSMiddleware

from app import models
from .database import engine
from .routers import conversation, user, auth, vote
from dotenv import load_dotenv, find_dotenv


_ = load_dotenv(find_dotenv())

models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Conversations API",
    version="1.0.0",
    summary="Talk with an AI, keep the conversations and listen to the answers.",
    description="""
REST API built with **FastAPI**, **PostgreSQL** and **Claude** (Anthropic).

* **Users**: create an account; passwords are stored hashed
* **Authentication**: OAuth2 with JWT access tokens
* **Conversations**: ask a question, keep the history, get a summary, listen to the answer
* **Votes**: like a conversation

The demo is limited to 20 questions a day per user. To try it, create a user, then use the **Authorize** button.

Built by [Mamadou Touré](https://siisi.site).
""",
    contact={"name": "Mamadou Touré", "url": "https://siisi.site"},
)

origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Generate a random secret key
secret_key = secrets.token_hex(199)

# Heroku provides the DATABASE_URL environment variable
ADMIN_DATABASE_URL = os.environ['ADMIN_DATABASE_URL']

app.include_router(conversation.router)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(vote.router)


@app.get("/", status_code=status.HTTP_200_OK)
async def root():
    return {"name": app.title, "version": app.version, "documentation": "/docs"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
