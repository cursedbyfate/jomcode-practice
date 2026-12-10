# Chapter 17: FastAPI routes supporting multipart image uploads on posts.
from uuid import UUID
from fastapi import Depends, FastAPI, File, Form, Response, UploadFile
from auth import current_user
import posts

app = FastAPI(title="JomCode Course Backend")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/posts")
def list_all():
    return posts.list_posts()


@app.get("/posts/{post_id}")
def read_one(post_id: int):
    return posts.get_post(post_id)


@app.post("/posts", status_code=201)
async def create(
    title: str = Form(),
    body: str = Form(),
    image: UploadFile | None = File(None),
    user_id: UUID = Depends(current_user),
):
    return await posts.save(None, user_id, title, body, image)


@app.put("/posts/{post_id}")
async def update(
    post_id: int,
    title: str = Form(),
    body: str = Form(),
    remove_image: bool = Form(False),
    image: UploadFile | None = File(None),
    user_id: UUID = Depends(current_user),
):
    return await posts.save(post_id, user_id, title, body, image, remove_image)


@app.delete("/posts/{post_id}", status_code=204)
def delete(post_id: int, user_id: UUID = Depends(current_user)):
    posts.delete_post(post_id, user_id)
    return Response(status_code=204)