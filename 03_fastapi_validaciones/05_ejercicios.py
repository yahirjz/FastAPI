#================== API De FastDelivery ===================

from typing import Annotated
from fastapi import FastAPI, Query, Path ,Body
from pydantic import BaseModel, Field

app = FastAPI()

class Pedido(BaseModel):
    plato: str
    precio : Annotated[float, Field(gt = 0)]

class Cliente(BaseModel):
    nombre: str
    direccion: str


@app.put("/order/{order_id}")
async def update_item(
    pedido: Pedido,
    cliente: Cliente,
    order_id: Annotated[int, Path(gt = 0, title = "Parametro orden_id")],
    q: Annotated[str | None, Query(title = "Sin cebolla")]= None,
    propina: Annotated[int, Body(gt = 0)] = None
):
    return{
         "Message": "Todo quedo muy bien", 
         "order_id":order_id, 
         "q":q, 
         "propina":propina, 
         "pedido":pedido, 
         "cliente":cliente
    }