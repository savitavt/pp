from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import uvicorn

# --------------------------
#  App setup
# --------------------------
app = FastAPI(title="Simple REST API", version="1.0.0")

# In-memory "database"
users_db = []

class User(BaseModel):
    id: int
    name: str
    email: str


# --------------------------
#  REST endpoints
# --------------------------
@app.get("/")
def root():
    return {"message": "Welcome to the REST API"}

@app.get("/users", response_model=List[User])
def list_users():
    return users_db

@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    for user in users_db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")

@app.post("/users", response_model=User)
def create_user(user: User):
    if any(u.id == user.id for u in users_db):
        raise HTTPException(status_code=400, detail="User ID already exists")
    users_db.append(user)
    return user

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    global users_db
    users_db = [u for u in users_db if u.id != user_id]
    return {"message": f"User {user_id} deleted"}


# --------------------------
#  Main entrypoint
# --------------------------
if __name__ == "__main__":
    # Run the server programmatically
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
