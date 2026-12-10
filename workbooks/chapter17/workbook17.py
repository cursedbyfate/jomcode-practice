import os
from io import BytesIO
from uuid import uuid4
from PIL import Image, UnidentifiedImageError
from fastapi import FastAPI, File, Form, UploadFile, HTTPException
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

app = FastAPI(title="Chapter 17 local storage lab")
LIMIT = 5 * 1024 * 1024


def storage():
    return create_client(os.environ["SUPABASE_URL"],
        os.environ["SUPABASE_SECRET_KEY"]).storage.from_("post-images")


@app.post("/inspect")
async def inspect(title: str = Form(), image: UploadFile = File()):
    raw = await image.read(LIMIT + 1)
    if len(raw) > LIMIT:
        raise HTTPException(413, "Image is too large")
    return {"title": title.strip(), "bytes": len(raw)}

# Worked example 1: shared Python setup (Slide 5)
import os
from io import BytesIO
from uuid import uuid4
from PIL import Image, UnidentifiedImageError
from fastapi import FastAPI, File, Form, UploadFile, HTTPException
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

app = FastAPI(title="Chapter 17 local storage lab")
LIMIT = 5 * 1024 * 1024


def storage():
    # Connect to the public "post-images" bucket in Supabase Storage
    return create_client(os.environ["SUPABASE_URL"],
        os.environ["SUPABASE_SECRET_KEY"]).storage.from_("post-images")


# Worked example 1: Receive a multipart form and check file size (Slide 6)
@app.post("/inspect")
async def inspect(title: str = Form(), image: UploadFile = File()):
    raw = await image.read(LIMIT + 1)
    if len(raw) > LIMIT:
        raise HTTPException(413, "Image is too large")
    return {"title": title.strip(), "bytes": len(raw)}


# Worked example 2: Verify real image content with Pillow (Slide 8)
def validated_extension(raw):
    try:
        with Image.open(BytesIO(raw)) as image:
            image.verify()
            kind = image.format
    except (UnidentifiedImageError, OSError) as error:
        raise HTTPException(422, "Choose a valid image") from error
    extension = {"PNG": "png", "JPEG": "jpg", "WEBP": "webp"}.get(kind)
    if extension is None:
        raise HTTPException(422, "Unsupported image format")
    return extension


# Worked example 3: Store a uniquely named image object in Supabase (Slide 10)
@app.post("/upload")
async def upload(image: UploadFile = File()):
    raw = await image.read(LIMIT + 1)
    if len(raw) > LIMIT:
        raise HTTPException(413, "Image is too large")
    extension = validated_extension(raw)
    path = f"lesson/{uuid4()}.{extension}"
    mime = "jpeg" if extension == "jpg" else extension
    storage().upload(path, raw, {"content-type": f"image/{mime}"})
    return {"path": path, "url": storage().get_public_url(path)}


# Worked example 4: Remove a practice object from Supabase (Slide 12)
@app.delete("/image", status_code=200)
def remove(path: str):
    if not path.startswith("lesson/") or ".." in path:
        raise HTTPException(422, "Only lesson objects are allowed")
    storage().remove([path])
    return {"removed": path}

# Exercise 1: Bounded size rule (Slide 14)
def is_valid_size(size: int) -> bool:
    return 0 < size <= LIMIT


assert is_valid_size(0) is False
assert is_valid_size(1) is True
assert is_valid_size(LIMIT) is True
assert is_valid_size(LIMIT + 1) is False


# Exercise 2: Replacement cleanup decision (Slide 15)
def cleanup_target(old_path: str | None, new_path: str | None) -> str | None:
    if old_path and old_path != new_path:
        return old_path
    return None


assert cleanup_target("a.jpg", "a.jpg") is None
assert cleanup_target("a.jpg", "b.jpg") == "a.jpg"
assert cleanup_target("a.jpg", None) == "a.jpg"
assert cleanup_target(None, "b.jpg") is None