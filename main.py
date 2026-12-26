from fastapi import FastAPI
from src.tasks.models import TaskModel 
from src.utls.db import Base,engine

Base.metadata.create_all(engine)


# Creating table of a todo app
