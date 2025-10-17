from pydantic import BaseModel
class ItemBase(BaseModel):
    name: str
    description: str | None = None
    price: int
class ItemCreate(ItemBase):
    pass    
class ItemResponse(ItemBase):
    id:int

    class config:
        orm_mode=True
