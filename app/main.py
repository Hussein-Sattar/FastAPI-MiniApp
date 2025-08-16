from fastapi import FastAPI
from .database import engine
#from . import models
from .routers import post, user, Auth, vote
from fastapi.middleware.cors import CORSMiddleware

#models.Base.metadata.create_all(bind=engine)
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(post.router)
app.include_router(user.router)
app.include_router(Auth.router)
app.include_router(vote.router)

@app.get("/")
def root():
    return f"Hi from main"