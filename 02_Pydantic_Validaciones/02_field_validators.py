# After: corre despues de las validaciones / trasformaciones de pydantic
# Before: corre antes de las validaciones / trasformaciones de pydantic
# Plain: Similar ala before pero termina al retornar el valor
# Wrap: Flexibles, se puede correr antes y despues de las validaciones de pydantic 

from typing import Annotated
from pydantic import AfterValidator, BaseModel, field_validator
## BaseModel es la clase base de la que deben heredar todas tus clases de datos validando todos los tipos  de varibles que definas 
## AfterValidator es un validadr extra que si o si contennga un usuario valido 

# ================= ANNOTATED =================

def es_par(value: int) -> int:
    if value % 2 == 1:
        raise ValueError(f"{value} no es un número par")
    return value

NumeroPar = Annotated[int, AfterValidator(es_par)]
## Paso 1 (int): Primero Pydantic verifica: "¿Es esto un número entero?".
## Si le mandas "hola", falla aquí y dice error de tipo.
## Si le mandas 5, pasa al siguiente nivel.
## Paso 2 (AfterValidator(es_par)): Una vez confirmado que es un entero, se ejecuta tu función: "Ok, es un entero, pero ¿es par?".
## Si es 5, tu función falla y devuelve el error personalizado.
## Si es 4, pasa y todo está correcto.


class Model1(BaseModel):
    my_number: NumeroPar

class Model2(BaseModel):
    other_number: Annotated[NumeroPar, AfterValidator(lambda v: v + 2)]

class Model3(BaseModel):
    lista_pares: list[NumeroPar]


# ejemplo: Model1 = Model1(my_number = 2)
# ejemplo: Model2 = Model2(other_number = 2)
# ejemplo: Model3 = Model3(lista_pares = [2, 4, 6])

# ================= DECORATORS =================
class Item(BaseModel):
    item_id: int
    price: float

    @field_validator("item_id", "price")
    def check_values(cls, value: int | float):
        if value < 0:
            raise ValueError("No puede ser negativo")
        return value
banana: Item = Item(item_id = -1, price = -1) ## Error 
