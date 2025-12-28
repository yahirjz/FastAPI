from fastapi import FastAPI, Query
from typing import Annotated
## importación de validaciones personales
from pydantic impor AfterValidator

app = FastAPI()
# Validaciones STRINGS
# max_length
# min_length
# pattern

# Validaciones NUMERICOS
# gt: greater than
# ge: greater or equal
# lt: less than
# le: less or equal

# Validaciones PERSONALES
def check_valid_id(id : int):
    if id % 2 != 0:
        raise ValueError("El id debe ser par")
    return id
    #async def read_items(q: Annotated[str | None, AfterValidator(check_valid_id)] = None):

## Validaciones METADATA
#title
#description
#alias
#deprecated

@app.get("/items/")

async def read_items(q: Annotated[str | None, Query(gt = 3, title = "Parametro q", description = "Parametro q", alias = "item-query", deprecated = True)] = None):
    results : dict = {"mensaje": "Acceso a get (read_items)"}
    if q:
        results.update({"q": q})
    return results