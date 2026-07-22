
from fastapi import FastAPI, Request

from .db.database import engine, Base
from .internal import admin
from .routers import auth, todo, user
from starlette import status
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.mount("/static", StaticFiles(directory="TodoApp/static"), name="static")

@app.get("/")
def home(request: Request):
    return RedirectResponse(url="/todos/all", status_code=status.HTTP_302_FOUND)

@app.get("/healthy", status_code=status.HTTP_200_OK)
def health_check():
    return { 'status': 'Healthy' }

app.include_router(auth.router)
app.include_router(todo.router)
app.include_router(admin.router)
app.include_router(user.router)
