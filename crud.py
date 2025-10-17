from sqlalchemy.orm import Session
from models import Item
from schemas import Itemcreate
def get_items(db:Session):
    return db.query(Item).all()
def get_item(db:Session,item_id):
    return db.query(Item).filter(Item.id==item_id).first()
def create_item(db:Session,item:Itemcreate):
      db_item = Item(name=item.name, description=item.description, price=item.price)
      db.add(db_item)
      db.commit()
      db.refresh(db_item)
      return db_item
def update_item(db:Session,item_id:int,item_data=Itemcreate):
        db_item = db.query(Item).filter(Item.id == item_id).first()
        if db_item():
                      db_item.name = item_data.name
                      db_item.description = item_data.description
                      db_item.price = item_data.price
                      db.commit()
                      db.refresh(db_item)
                      return db_item
def delete_item(db: Session, item_id: int):
    db_item = db.query(Item).filter(Item.id == item_id).first()
    if db_item:
        db.delete(db_item)
        db.commit()
    return db_item
     
