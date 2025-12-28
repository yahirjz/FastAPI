from fastapi import FastAPI

app = FastAPI()

cars_list : list[dict] = [
    {"car_name": "bmw"},
    {"car_name": "audi"},
    {"car_name": "mercedes"},
    {"car_name": "vw"},
]

@app.get("/cars/")
##skip y limit son parametros de consulta
##skip es el numero de elementos que se van a saltar
##limit es el numero de elementos que se van a mostrar
async def get_cars(skip:int, limit:int):
    return cars_list[skip:skip+limit]