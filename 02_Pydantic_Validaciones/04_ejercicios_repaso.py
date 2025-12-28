from _ctypes import resize
from pydantic import BaseModel,AfterValidator, model_validator 
from typing_extensions import Self
from typing import Annotated
# ================= Nivel 1: El sistema de reservas =================

def cantidad_personas(value: int) -> int:
    if value < 1 or value >= 10:
        raise ValueError("La cantidad de personas debe ser mayor a 0 y menor a 10")
    return value

CantidadPersonas = Annotated[int, AfterValidator(cantidad_personas)]

class Reserva(BaseModel):
    cantidad_personas: CantidadPersonas
    fecha_entrada: int
    fecha_salida: int
    
    @model_validator(mode = "after")
    def check_dates(self) -> Self:
        if self.fecha_entrada > self.fecha_salida:
            raise ValueError("La fecha de entrada debe ser posterios a la fecha de salida")
        return self

# date1: Reserva = Reserva(cantidad_personas = 5, fecha_entrada = 18, fecha_salida = 20)

# ================= Nivel 2: El carrito de compras =================

def codigo_descuento(value: str) -> str:
    value = value.upper()
    
    if not value.startswith("DESC-"):
        raise ValueError("El código de descuento debe comenzar con DESC-")
    return value

class Carrito (BaseModel):
    codigo_descuento: Annotated[str, AfterValidator(codigo_descuento)]
    usa_descuento: bool

    @model_validator(mode = "after")
    def check_descuento(self) -> Self:
        if self.usa_descuento == True and self.codigo_descuento == "":
            raise ValueError("El código de descuento no puede estar vacío")
        return self

descuento1: Carrito = Carrito(codigo_descuento = "", usa_descuento = True)
            