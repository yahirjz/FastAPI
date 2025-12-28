from pydantic import BaseModel
from fastapi import FastAPI

class User(BaseModel):
    id: int
    nombre: str
    email: str
    edad: int | None =  None ## para que sea opcional
    activo: bool

app = FastAPI()

@app.get("/users/")
def get_users():
    return "Lista de usuarios"

@app.post("/users/")
def create_user(user: User):
    return {
        ## Capitalize convierte la primera letra en mayuscula
        "mensaje": f"Usuario {user.nombre.capitalize()} creado exitosamente",
        "datos": user
    }


## --- EJEMPLO SIN QUERY PARAMS ---  
# @app.put("/users/{user_id}")
# def update_user(user_id: int, user: User):
#     return{"user_id": user_id, **user.model_dump()}
#     ## ** user.model_dump() convierte el objeto en un diccionario
#     ## nosda algo asi 
#         # {
#         # "user_id": 123,
#         # "id": 1,
#         # "nombre": "pepe"
#         # }
#     ## sin lo ** nos daria algo como esto
#         # {
#         # "user_id": 123,
#         # "user": { "id": 1, "nombre": "pepe" }
#         # }



## --- EJEMPLO CON QUERY PARAMS ---
@app.put("/users/{user_id}")
def update_user(user_id: int, user: User, q: str | None = None): ## q es un parametro de query que podemos hacer por defecto
    result = {"user_id": user_id, **user.model_dump()}
    if q:
        result.update({"q": q}) ## update agrega un nuevo valor al diccionario
    return result
    ## Y OBTENEMOS ALGO COMO ESTO 

        # "user_id": 27,  <--- parametro de la url que le pusimos en la ruta
        # "id": 1,
        # "nombre": "Jair",
        # "email": "email@emil.com",
        # "edad": 22,
        # "activo": true,
        # "q": "cualquiercosa" <--- parametro de la query que agregamos en params
