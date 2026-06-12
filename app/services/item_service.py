from typing import List, Optional
from app.models.item import ItemResponse, ItemCreate, ItemUpdate

# Mock Database
db = []
id_counter = 1

class ItemService:
    @staticmethod
    def create_item(item_data: ItemCreate) -> ItemResponse:
        global id_counter
        item = ItemResponse(id=id_counter, **item_data.model_dump())
        db.append(item)
        id_counter += 1
        return item

    @staticmethod
    def get_all_items() -> List[ItemResponse]:
        return db

    @staticmethod
    def get_item_by_id(item_id: int) -> Optional[ItemResponse]:
        return next((item for item in db if item.id == item_id), None)

    @staticmethod
    def update_item(item_id: int, item_data: ItemUpdate) -> Optional[ItemResponse]:
        item = ItemService.get_item_by_id(item_id)
        if item:
            update_data = item_data.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                setattr(item, key, value)
            return item
        return None

    @staticmethod
    def delete_item(item_id: int) -> bool:
        item = ItemService.get_item_by_id(item_id)
        if item:
            db.remove(item)
            return True
        return False
