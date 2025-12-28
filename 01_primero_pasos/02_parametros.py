from fastapi import FastAPI

app = FastAPI()

## Ruta fija 
@app.get("/books/favorite")
async def favorite_book():
    return {"title": "lo que el viento se llevó"}

## Ruta con parametro
@app.get("/books/{book_id}")
async def get_book(book_id:int):
    return {"book_id": book_id}

    ## NOTA!!: Las rutas  fijas siempre van antes de las rutas con parametros