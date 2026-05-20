from pydantic import BaseModel
from uuid  import UUID
from typing import Optional,List

class Item(BaseModel):
    category_uuids: List[UUID]
    price: int
    title:str
    uuid:UUID

class ItemsResponse(BaseModel):
    items: List[Item]
    user_uuid:UUID