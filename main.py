from fastapi import FastAPI
from fastapi import HTTPException

app = FastAPI()

items = []

@app.get("/")
def home():
    return {"message": "Hello"}

@app.post("/items")
def create_item(item: str):
    items.append(item)
    return {"message": "Item created", "item": item}    


@app.get("/items/{item_id}")
def get_item(item_id: int):
    try:
        item = items[item_id]
        return {"item": item}
    except IndexError:
        raise HTTPException(status_code=404, detail="아이템을 찾을 수 없습니다.")