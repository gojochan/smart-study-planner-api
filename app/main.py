from fastapi import FastAPI
from app.schemas import UserRegister
from app.security import get_password_hash

app = FastAPI(title="Smart Study Planner API")

# --------------------
# Home Route
# --------------------
@app.get("/")
def home():
    return {"message": "Smart Study Planner API is running"}

# --------------------
# Register Route
# --------------------
@app.post("/register")
def register(user: UserRegister):
    hashed_password = get_password_hash(user.password)
    return {
        "email": user.email,
        "hashed_password": hashed_password
    }
