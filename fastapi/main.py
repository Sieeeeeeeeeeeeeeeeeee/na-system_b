from fastapi import FastAPI
from db import create_user, read_user, update_user, delete_user

app = FastAPI()


@app.post("/create_user")
async def api_create_user(username: str, password: str):
    await create_user(username, password)
    return "created"


@app.post("/read_user")
async def api_read_user():
    result = await read_user()
    return result


@app.post("/update_user")
async def api_update_user(id: int, username: str, password: str):
    await update_user(id, username, password)
    return "updated"


@app.post("/delete_user")
async def api_delete_user(id: int):
    await delete_user(id)
    return "deleted"