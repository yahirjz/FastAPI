#activar mi entorno virtual: source venv/bin/activate
#desactivar mi entorno virtual: deactivate
# INTALAR FASTAPI ES: pip install "fastapi[standard]" 
from fastapi import FastAPI # Importar la clase FastAPI

app = FastAPI() # Crear una instancia de la clase FastAPI

@app.get("/") # Crear una ruta
async def root():
    return { "message": "Hello world"}

    #para correr mi codigo es: fastapi dev 01_intro.py