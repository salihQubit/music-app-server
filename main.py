from __data_base import engine
from fastapi import FastAPI
from models.base import Base
from routes.auth import *
app = FastAPI()

app.include_router(router, prefix = "/auth")

Base.metadata.create_all(engine)