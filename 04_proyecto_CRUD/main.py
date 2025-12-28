from pydantic import BaseModel, Field
from typing import Literal , Annotated
from fastapi import FastAPI, Query, HTTPException
from itertools import count

## id_generator es un contador que inicia en 1
id_generator = count( start = 1)

## Cada vez que se llama a obtener_nuevo_id() se retorna el siguiente numero
def obtener_nuevo_id() -> int:
    return next(id_generator)

## clase base para tareas
class TareaBase(BaseModel):
    titulo: Annotated[str, Field(min_length = 3)]
    estado: Literal["pendiente", "completado"] = "pendiente"

## class TareaCreate hereda de TareaBase
class TareaCreate(TareaBase):
    pass

## class TareaUpdate hereda de TareaBase
class TareaUpdate(BaseModel):
    titulo: Annotated[str, Field(min_length = 3)]
    estado: Literal["pendiente", "completado"]

## class Tarea hereda de TareaBase y agrega el id
class Tarea(TareaBase):
    id: int = Annotated[int, Field(gt = 0)]

## class FilterParams crea un modelo de datos para los filtros
class FilterParams(BaseModel):
    limit: Annotated[ int, Field(gt = 1)] = 5 
    offset: Annotated[int, Field(ge = 0)] = 0
    estado: Literal["pendiente", "completado"] | None = None
    search: str | None = None


## fake_db es una lista de tareas
fake_db: list[Tarea] = [
    Tarea(id=obtener_nuevo_id(), titulo= "Estudiar Python", estado= "pendiente"),
    Tarea(id=obtener_nuevo_id(), titulo= "Lavar la ropa", estado= "completado"),
    Tarea(id=obtener_nuevo_id(), titulo= "Leer un libro", estado= "pendiente"),
    Tarea(id=obtener_nuevo_id(), titulo= "Ir al gimnasio", estado= "completado"),
    Tarea(id=obtener_nuevo_id(), titulo= "Comprar comida", estado= "pendiente"),
    Tarea(id=obtener_nuevo_id(), titulo= "Limpiar el cuarto", estado= "pendiente"),
    Tarea(id=obtener_nuevo_id(), titulo= "Pagar cuentas", estado= "completado"),
    Tarea(id=obtener_nuevo_id(), titulo= "Llamar a mamá", estado= "pendiente"),
    Tarea(id=obtener_nuevo_id(), titulo= "Revisar correo", estado= "pendiente"),
    Tarea(id=obtener_nuevo_id(), titulo= "Lavar carro", estado= "pendiente"),
]

app = FastAPI()

# ============== Obtenemos todas las tareas ===================
@app.get("/tareas/", response_model=list[Tarea])
async def get_tareas(filter_params: Annotated[FilterParams, Query()]):
    #Filtrar tareas por estado
    tareas_filtradas = (
        [t for t in fake_db if t.estado == filter_params.estado]
        if filter_params.estado
        else fake_db
    )
    #Filtrado por search
    if filter_params.search:
        tareas_filtradas = [ t for t in tareas_filtradas if filter_params.search.lower() in t.titulo.lower()]
    #aplicar paginacion
    return tareas_filtradas[filter_params.offset: filter_params.offset + filter_params.limit]

# ============== Obtenemos una tarea por id ===================
@app.get("/tareas/{id}", response_model=Tarea)
def get_tarea(id: int):
   #Recorremos la lista buscando la tarea
   for tarea in fake_db:
    if tarea.id == id:
        return tarea # devolvemos lo encontrado

   # Si terminamos el bucle y no retornamos nada, entonces lanzamos el error
   raise HTTPException(status_code=404, detail="Tarea no encontrada")

# ============== Creamos una tarea ===================
@app.post("/tareas/", response_model = Tarea, status_code = 201)
def create_tarea(tarea: TareaCreate):
    nuevo_id: int = obtener_nuevo_id()
    ##nueva_tarea: Tarea = Tarea(id = nuevo_id, **tarea.model_dump()) y aqui es donde agrego el id de mi clase tarea y le agrego todos los demans campos de mi elemento con **tarea.model_dump
    nueva_tarea: Tarea = Tarea(id = nuevo_id, **tarea.model_dump())
    fake_db.append(nueva_tarea)
    ## retornamos la nueva tarea que hicimos 
    return nueva_tarea 

@app.put("/tareas/{id}", response_model = Tarea)
def update_tarea(id: int , datos: TareaUpdate):
    # Recorremos la lista buscando la tarea
    for i, t in enumerate(fake_db):
        # Si encontramos la tarea
        if t.id == id:
            # Actualizamos la tarea
            tarea_actualizada = t.model_copy(update = datos.model_dump())
            # Reemplazamos la tarea en la lista 
            fake_db[i] = tarea_actualizada

            return tarea_actualizada
    #si el bucle termina y no retornamos nada, entonces lanzamos el error
    raise HTTPException (status_code = 404, detail = "Tarea no encontrada")

@app.delete("/tareas/{id}", response_model = Tarea, status_code = 200)
def delete_tarea(id: int):
    for i, t in enumerate(fake_db):
        if t.id == id:
            del fake_db[i]  
            return "Tarea eliminada"
    raise HTTPException(status_code = 404, detail = "Tarea no encontrada")
