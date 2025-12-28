
# ================== EJEMPLO NIVEL 2 ==================
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

fake_db = {
    "username": "yair",
    "password": "secret123"
}

fake_users_db = []

class User(BaseModel):
    username: str
    password: str


app = FastAPI()

@app.post("/login/")
def post_login(user:User):
    for usuario in fake_users_db:
        if usuario["username"] == user.username and usuario["password"] == user.password:
            return { "mensaje": "Bienvenido"}
    raise HTTPException(status_code = status.HTTP_401_UNAUTHORIZED, detail="Credenciales incorrectas")

@app.post("/registro/")
def post_registro(user: User):
    fake_users_db.append(user.model_dump())
    return { "mensaje": "Usuarios creado"}


