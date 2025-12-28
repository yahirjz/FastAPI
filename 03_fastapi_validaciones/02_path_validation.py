from typing import Annotated
from fastapi import FastAPI, Query, Path

app = FastAPI()
 ## las validaciones para Path son similares a las de Query

@app.get("/items/{item_id}")
async def read_items(
    item_id: Annotated[int, Path(ge = 1, titel = "Parametro item_id")]
    q: Annotated[str | None, Query(max_length = 50)] = None,
    ):