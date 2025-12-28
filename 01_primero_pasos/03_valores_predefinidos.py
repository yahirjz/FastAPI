from enum import Enum ## Enum nos permite crear tipos de datos enumarados
from fastapi import FastAPI
class CarDealer(Enum):
    honda = "honda"
    bmw = "bmw"
    ford = "ford"
    
app = FastAPI()

@app.get("/models/{car_dealer}")
async def get_models(car_dealer: CarDealer):
    if car_dealer is CarDealer.honda: ## Compara el valor de la variable con el valor de la constante
        return{"car_dealer": car_dealer, "message": "Honda es japones"}
    if car_dealer.value == "bmw": ## Compara el valor de la variable con el valor de la constante
        return{"car_dealer": car_dealer, "message": "BMW es aleman"}
    return{"car_dealer": car_dealer, "message": "Ford es americano"}
    