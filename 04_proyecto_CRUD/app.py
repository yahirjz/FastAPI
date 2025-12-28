from pydantic import BaseModel, Field
from fastapi import FastAPI, Query, HTTPException
from typing import Literal , Annotated
from itertools import count

## Generador de id
id_generator = count(start = 1)

## Función para obtener un nuevo id
def obtener_nuevo_id() -> int:
    return next(id_generator)

## Clase base para libros
class LibroBase(BaseModel):
    titulo: Annotated[str, Field(min_length = 3)]
    autor: Annotated[str, Field(min_length = 3)]
    genero: Literal["terror", "fantasia", "ciencia ficción"] = "terror"
    estado: Literal["disponible", "prestado"] = "disponible"
    año_publicacion: Annotated[int, Field(gt =1000)]

## Clase para crear libros
class LibroCreate(LibroBase):
    pass

## Clase para libros
class Libro(LibroBase):
    id: Annotated[int, Field(gt = 0)]

class FilterParams(BaseModel):
    limit: Annotated[int, Field(gt = 1)] = 5
    offset: Annotated[int, Field(ge = 0)] = 0
    search: str | None = None
    genero: Literal["terror", "fantasia", "ciencia ficción"] | None = None
    estado: Literal["disponible", "prestado"] | None = None
    año_publicacion: int | None = None

fake_db: list[Libro] = [
    Libro(id = obtener_nuevo_id(), titulo = "El señor de los anillos", autor = "J.R.R. Tolkien", genero = "fantasia", estado = "prestado", año_publicacion = 1954),
    Libro(id = obtener_nuevo_id(), titulo = "Cien años de soledad", autor = "Gabriel Garcia Marquez", genero = "fantasia", estado = "disponible", año_publicacion = 1967),
    Libro(id = obtener_nuevo_id(), titulo = "El hobbit", autor = "J.R.R. Tolkien", genero = "fantasia", estado = "disponible", año_publicacion = 1937),
    Libro(id = obtener_nuevo_id(), titulo = "El principito", autor = "Antoine de Saint-Exupéry", genero = "fantasia", estado = "prestado", año_publicacion = 1943),
    Libro(id = obtener_nuevo_id(), titulo = "El Quijote", autor = " Miguel de Cervantes", genero = "fantasia", estado = "disponible", año_publicacion = 1605),

]

app = FastAPI()

# ============== GET obtener todos los libros ===================
@app.get("/libros/", response_model = list[Libro])
def get_libros(filter_params: Annotated[FilterParams, Query()]):
    ### 
    libros_filtrados = [libro for libro in fake_db if libro.estado == filter_params.estado] if filter_params.estado else fake_db
    ##search filtra por titulo
    if filter_params.search:
        libros_filtrados = [libro for libro in libros_filtrados if filter_params.search.lower() in libro.titulo.lower()]
    ## genero filtra por genero
    if filter_params.genero:
        libros_filtrados = [libro for libro in libros_filtrados if libro.genero.lower() == filter_params.genero.lower()]
    ## estado filtrar por estado
    if filter_params.estado:
        libros_filtrados = [libro for libro in libros_filtrados if libro.estado.lower() == filter_params.estado.lower()]

##offset ignora los 10 primeros y le damos los siguientes 5
    return libros_filtrados[filter_params.offset: filter_params.offset + filter_params.limit]

## ============== GET obtener un libro por id ===================
@app.get("/libros/{id}", response_model = Libro)
def get_libro(id: int):
    for libro in fake_db:
        if libro.id == id:
            return libro
    raise HTTPException(status_code = 404, detail = "Libro no encontrado")

## ============== POST crear un libro ===================
@app.post("/libros/", response_model = Libro, status_code = 201)
def create_libro(libro: LibroCreate):
    # creamos el nuevo id
    nuevo_id: int = obtener_nuevo_id()
    #creamos nuevo libro
    nuevo_libro: Libro = Libro(id = nuevo_id, **libro.model_dump())
    ##agregamos el nuevo libro a la lista
    fake_db.append(nuevo_libro)
    ## retornamos el nuevo libro
    return nuevo_libro