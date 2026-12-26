from fastapi import APIRouter,Depends,status
from sqlalchemy.orm import Session


from src.tasks import controller


task_routes = APIRouter(prefix="/tasks")


@task_routes.post("/create")
def create_task():
    return controller.create_task()

@user_routes.post("/register")
def register(body:,db=)