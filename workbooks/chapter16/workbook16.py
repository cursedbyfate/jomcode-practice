#cd workbooks\chapter16
#python -m uvicorn workbook16:app --reload --port 8000


import os
from uuid import UUID
from typing import Annotated
from dotenv import load_dotenv
from supabase import create_client
from fastapi import FastAPI, Header, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel

load_dotenv()
app = FastAPI(title="Chapter 16 authentication lab")
bearer = HTTPBearer(auto_error=False)


def client():
    return create_client(os.environ["SUPABASE_URL"], os.environ["SUPABASE_PUBLISHABLE_KEY"])


class Credentials(BaseModel):
    email: str
    password: str

#Worked example 1: Register a practice account

@app.post("/signup")
def signup(payload: Credentials):
    try:
        result = client().auth.sign_up(payload.model_dump())
        return {
            "user_id": str(result.user.id),
            "confirmation_required": result.session is None,
        }
    except Exception as error:
        raise HTTPException(400, "Signup failed; inspect Supabase settings") from error


#Worked example 2: Sign in and receive a token


@app.post("/login")
def login(payload: Credentials):
    try:
        session = client().auth.sign_in_with_password(payload.model_dump()).session
        if session is None:
            raise ValueError("No session")
        return {"access_token": session.access_token}
    except Exception as error:
        raise HTTPException(401, "Sign in failed") from error


# Worked example 3: Verify the bearer token

def current_user(credentials: Annotated[
    HTTPAuthorizationCredentials | None, Depends(bearer)]):
    if credentials is None:
        raise HTTPException(401, "Sign in to continue")
    try:
        user = client().auth.get_user(credentials.credentials).user
        return UUID(str(user.id))
    except Exception as error:
        raise HTTPException(401, "Invalid or expired session") from error


# Worked example 4: Ownership check

@app.get("/owned/{author_id}")
def owned(author_id: UUID, user_id: UUID = Depends(current_user)):
    if user_id != author_id:
        raise HTTPException(403, "You can only edit your own posts")
    return {"allowed": True}



# Exercise 1: Identity endpoint
@app.get("/me")
def me(user_id: UUID = Depends(current_user)):
    return {"id": str(user_id)}



# Exercise 2: Permission decision
def can_edit(user_id: UUID | None, author_id: UUID) -> bool:
    return user_id is not None and user_id == author_id


# Test the three acceptance cases
owner_id = UUID("927fadbe-ac9f-436c-9186-5e3288da22df")
other_id = UUID("927fadbe-ac9f-436c-9186-5e3288da22d0")

print("Anonymous:", can_edit(None, owner_id))
print("Owner:", can_edit(owner_id, owner_id))
print("Other user:", can_edit(other_id, owner_id))
