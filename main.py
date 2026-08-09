from fastapi import FastAPI, Query, HTTPException
from data import menu_items
from models import MenuItem, MenuResponse
app = FastAPI(
    title = "Chai Point — Brewed For You",
    description="Chai Point brings the authentic taste of freshly brewed chai to your doorstep — fast, convenient, and customizable. Browse a curated menu of classic masala chai, flavoured teas, and snacks; customize strength, sugar, milk type, and add-ons; and reorder your favorites in one tap."
)

@app.get("/")
def root():
    return {"message":"Welcome to Chai Point. Your one and only one destination for freshly brewed chai."}

@app.get("/menu")
def get_menu(category: str | None = Query(None, description="Filter by chai or snacks")):
    if category:
        filtered = [item for item in menu_items if item["category"]==category.lower()]
        if not filtered:
            raise HTTPException(status_code=404, detail=f'No item found in category: {category}')
        return MenuResponse(count=len(filtered), items=filtered)
    return MenuResponse(count=len(menu_items), items=menu_items)

@app.get("/menu/{item_id}", response_model=MenuItem)
def get_item(item_id: int):
    for item in menu_items:
        if item["id"] == item_id:
            return item

    raise HTTPException(
        status_code=404,
        detail=f"Menu item with {item_id} not found"
    )