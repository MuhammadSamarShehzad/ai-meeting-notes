from fastapi import FastAPI
from schemas.user import UserCreate

app = FastAPI()

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/register")
def register_user(user: UserCreate):
    return {
        "email:": user.email,
        "password": user.password,
        "password_length": len(user.password)
    }