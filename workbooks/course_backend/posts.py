# Chapter 17: post persistence with bounded image upload, replacement, and cleanup.
from fastapi import HTTPException
from psycopg.rows import dict_row
from database import connection
from storage import cleanup, image_url, store_image


def serialize(row):
    return {
        "id": row["id"],
        "author_id": str(row["author_id"]),
        "title": row["title"],
        "body": row["body"],
        "image_path": row.get("image_path"),
        "image_url": image_url(row.get("image_path")),
        "created_at": row["created_at"],
        "updated_at": row["updated_at"],
    }


def list_posts():
    with connection() as conn, conn.cursor(row_factory=dict_row) as cur:
        cur.execute("select * from public.jomcode_lesson_posts order by id desc")
        return [serialize(row) for row in cur.fetchall()]


def get_post(post_id):
    with connection() as conn, conn.cursor(row_factory=dict_row) as cur:
        cur.execute("select * from public.jomcode_lesson_posts where id=%s", (post_id,))
        row = cur.fetchone()
    if row is None:
        raise HTTPException(404, "Post not found")
    return serialize(row)


async def save(post_id, user_id, title, body, image=None, remove_existing=False):
    title = title.strip()
    body = body.strip()
    if not title or not body:
        raise HTTPException(422, "Title and body are required")

    if post_id is not None:
        with connection() as conn, conn.cursor(row_factory=dict_row) as cur:
            cur.execute("select * from public.jomcode_lesson_posts where id=%s", (post_id,))
            existing = cur.fetchone()
        if existing is None:
            raise HTTPException(404, "Post not found")
        if existing["author_id"] != user_id:
            raise HTTPException(403, "Only the author may change this post")

    new_path = await store_image(image, user_id)
    old_path = None
    try:
        with connection() as conn, conn.cursor(row_factory=dict_row) as cur:
            if post_id is None:
                cur.execute(
                    """insert into public.jomcode_lesson_posts (author_id, title, body, image_path)
                       values (%s, %s, %s, %s) returning *""",
                    (user_id, title, body, new_path),
                )
            else:
                cur.execute(
                    "select * from public.jomcode_lesson_posts where id=%s for update",
                    (post_id,),
                )
                old = cur.fetchone()
                if old is None:
                    raise HTTPException(404, "Post not found")
                if old["author_id"] != user_id:
                    raise HTTPException(403, "Only the author may change this post")
                old_path = old.get("image_path")
                next_path = new_path if new_path else (None if remove_existing else old_path)
                cur.execute(
                    """update public.jomcode_lesson_posts
                       set title=%s, body=%s, image_path=%s, updated_at=now()
                       where id=%s returning *""",
                    (title, body, next_path, post_id),
                )
            row = cur.fetchone()
    except Exception:
        cleanup(new_path)
        raise

    if old_path and old_path != row.get("image_path"):
        cleanup(old_path)
    return serialize(row)


def delete_post(post_id, user_id):
    with connection() as conn, conn.cursor(row_factory=dict_row) as cur:
        cur.execute("select * from public.jomcode_lesson_posts where id=%s for update", (post_id,))
        row = cur.fetchone()
        if row is None:
            raise HTTPException(404, "Post not found")
        if row["author_id"] != user_id:
            raise HTTPException(403, "Only the author may delete this post")
        cur.execute("delete from public.jomcode_lesson_posts where id=%s", (post_id,))
    cleanup(row.get("image_path"))