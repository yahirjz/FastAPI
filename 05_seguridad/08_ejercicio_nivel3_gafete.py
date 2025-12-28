# Nivel 3: El Gafete Standard (OAuth2PasswordBearer)
# Objetivo: Entender la "magia" del candadito en la documentación de FastAPI.

# Usar OAuth2PasswordBearer.
# Hacer que aparezca el botón "Authorize" en /docs.
# Crear una ruta protegida que simplemente lea el token del formulario de login.


from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from typing import Annotated

fake_users_db = {
    "yahir": {
        "username": "yahir",
        "full_name": "yahir juarez",
    }
}

app = FastAPI()

oauth2_scheme: OAuth2PasswordBearer = OAuth2PasswordBearer(tokenUrl="token")

async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)]):
    # SIMULACIÓN: Aquí fingimos que el token es el username
    # En la vida real, aquí decodificaríamos el JWT
    user = fake_users_db.get(token)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido (o usuario no encontrado)",
            headers={"WWW-Authenticate": "Bearer"},
        )
    return user

@app.post("/token")
def login(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    user = fake_users_db.get(form_data.username)
    if not user:
        raise HTTPException(status_code=400, detail="Usuario incorrecto")
    
    # TRUCO: Devolvemos el username como si fuera el access_token
    return {"access_token": user["username"], "token_type": "bearer"}

@app.get("/users/me")
async def read_users_me(current_user: Annotated[dict, Depends(get_current_user)]):
    return current_user