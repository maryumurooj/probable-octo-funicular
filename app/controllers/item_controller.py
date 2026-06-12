from fastapi import APIRouter, HTTPException, status
from app.models.item import ItemResponse, ItemCreate, ItemUpdate
from app.services.item_service import ItemService

router = APIRouter(prefix="/items", tags=["Items"])

@router.post("/", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
def create_item(item: ItemCreate):
    return ItemService.create_item(item)

@router.get("/", response_model=list[ItemResponse])
def read_items():
    return ItemService.get_all_items()

@router.get("/{item_id}", response_model=ItemResponse)
def read_item(item_id: int):
    item = ItemService.get_item_by_id(item_id)
    if not item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return item

@router.put("/{item_id}", response_model=ItemResponse)
def update_item(item_id: int, item: ItemUpdate):
    updated_item = ItemService.update_item(item_id, item)
    if not updated_item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return updated_item

@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int):
    if not ItemService.delete_item(item_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return None
