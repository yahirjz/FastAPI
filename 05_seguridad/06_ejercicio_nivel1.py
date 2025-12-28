# ================== EJEMPLO NIVEL 1 ==================
# Nivel 1: El "Club Privado" (API Key Simple)
# Objetivo: Entender cómo funcionan las Dependencias (Depends) y los Headers.

# Sin librerías de seguridad complejas.
# Crear una función verificar_llave que revise si un header trae la palabra "secreto".
# Si no la trae, lanza error 401.
from fastapi import FastAPI, HTTPException, status, Header, Depends
from typing import Annotated

app = FastAPI()

# 1. Creamos la funcion verificadora (la dependencia)
# Usamos Header() para decirle que busque la llave en los encabezados
def verificar_llave(llave: Annotated[str, Header()]):
    if llave != "secreto":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Llave invalida: No tienes permiso para entrar al club"
        )
    return llave

# 2. Protegemos la ruta
@app.get("/club-privado")
# Depends(verificar_llave) ejecuta la funcion antes de entrar aqui
def entrar_al_club(llave_validada: Annotated[str, Depends(verificar_llave)]):
    return {"mensaje": "Bienvenido al club VIP", "tu_llave": llave_validada}
