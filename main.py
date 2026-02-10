from fastapi import FastAPI
from pydantic import BaseModel  

app = FastAPI()

class Item(BaseModel):
    text:str
    is_completed:bool = False


toDoList = []

@app.get("/items", response_model=list[Item])
def getList():
    return toDoList

@app.post("/items")
def add_item(item: Item):
    toDoList.append(item)
    return{ "item": item}


@app.delete("/items/{item_id}")
def delte_item(item_id: int):
    toDoList.pop(item_id)
    return {"item deleted"}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    toDoList[item_id] = item
    return {"item updated", item}