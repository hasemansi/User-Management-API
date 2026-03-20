from fastapi import FastAPI
from db import engine
from routes import UserRoutes
import models

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {
        "message":"User Management API Running......!!!!"
    }

app.include_router(UserRoutes.router)


 
