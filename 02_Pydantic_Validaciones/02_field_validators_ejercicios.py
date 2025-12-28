from typing import Annotated ## Annotated es un tipo de dato que permite agregar metadatos a un tipo de dato
from pydantic import BaseModel, AfterValidator

# ==================== EJERCICIO NIVEL 1 ====================
def verificar_edad(value: int) -> int:
    if value < 18:
        raise ValueError("Eres menor de edad")
    return value

MayorDeEdad = Annotated[int, AfterValidator(verificar_edad)]

class Persona(BaseModel):
    edad: MayorDeEdad 
#ejemplo : Persona = Persona(edad = 19)

# ==================== EJERCICIO NIVEL 2 ====================
def formato_hashtag(value: str) -> str:
    if value[0] != '#':
       value = f"#{value}"

    if " " in value:
        value = value.replace(" ", "_")
    return value

Tag = Annotated[str, AfterValidator(formato_hashtag)]

class Tweet(BaseModel):
    hashtag: Tag

ejemplo : Tweet = Tweet(hashtag = "#hola mundo")
print(ejemplo)
