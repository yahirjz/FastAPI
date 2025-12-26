from fastapi import FastAPI, Depends
from typing import Annotated
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel

app = FastAPI()

# Inicializamos el esquema de autenticación
oauth2_scheme: OAuth2PasswordBearer = OAuth2PasswordBearer(tokenUrl="token")

# Definimos el modelo de usuario "publico"
class User(BaseModel):
    username: str
    email: str | None = None
    full_name: str | None = None
    disabled: bool | None = None

# Definimos el modelo de usuario "privado"
## simulamos que el usuario tiene un password hasheado que se almacena en la base de datos y nunca lo deveriamos devolver
class UserInDB(User):
    hashed_password: str


fake_users_db: dict = {
    "jair": {
        "username": "jair",
        "full_name": "Jair",
        "email": "jair@example.com",
        "disabled": False,
        "hashed_password": "fakehashedsecret",
    },
    "alice": {
        "username": "alice",
        "full_name": "Alice Wonderson",
        "email": "alice@example.com",
        "disabled": True,
        "hashed_password": "fakehashedsecret2",
    },
}

def fake_hash_password(password: str) -> str:
    return "fakehashed" + password

# Buscamos al usuario en el diccionario de usuarios simulados
## ¿Qué hace? Es tu "consulta a la base de datos".
## Recibe la base de datos completa (db) y un usuario a buscar (username).
## Si el usuario existe en el diccionario, crea y devuelve un objeto UserInDB con sus datos.
## **db[username] es un truco de Python para desempaquetar el diccionario: convierte {"username": "jair", ...} en argumentos username="jair", ... para crear el objeto UserInDB.
def get_user(db: dict, username: str) -> UserInDB | None:
    if username in db:
        return UserInDB(**db[username])
    return None


# Decodificamos el token
def fake_decode_token(token: str) -> UserInDB | None:
    return get_user(fake_users_db, token)


# Obtenemos el usuario actual
## Depends(oauth2_scheme): Antes de ejecutar tu código, FastAPI busca automáticamente el header Authorization: Bearer <token> en la petición del cliente. Extrae ese <token> y lo pasa aquí.
## Llama a fake_decode_token(token) para ver si ese token corresponde a un usuario real.
## Si existe, devuelve el usuario. Si no existe (o el token es inválido), en este código básico devolvería None (aunque en un código ideal debería lanzar un error 401, aquí lo mantiene simple).
async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    user = fake_decode_token(token) ## llamamos a fake_decode_token(token) para ver si ese token corresponde a un usuario real.
    return user


#Al declarar current_user: ... Depends(get_current_user), le dices a FastAPI: "No ejecutes esta función hasta que 
# get_current_user haya terminado y me haya dado un usuario válido".
# Si get_current_user devuelve un usuario, ese usuario se guarda en la variable current_user.
# Finalmente, la función solo devuelve esos datos. Como resultado, ves tu propia información de usuario en formato JSON.
@app.get("/user/me")
async def read_users_me(current_user: Annotated[User, Depends(get_current_user)]):
    return current_user
