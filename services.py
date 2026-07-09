from fastapi import HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from models import MenuItem
from schemas import MenuItemCreate, MenuItemUpdate


def get_all_menu_items(db: Session):
    return db.query(MenuItem).all()


def get_menu_item_by_id(item_id: int, db: Session):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Menu item not found"
        )

    return item

def create_menu_item(menu: MenuItemCreate, db: Session):

    existed = db.query(MenuItem).filter(
        MenuItem.dish_code == menu.dish_code
    ).first()

    if existed:
        raise HTTPException(
            status_code=400,
            detail="Dish code already exists"
        )

    new_item = MenuItem(
        dish_code=menu.dish_code,
        dish_name=menu.dish_name,
        calorie_count=menu.calorie_count,
        price=menu.price,
        status=menu.status
    )

    try:
        db.add(new_item)
        db.commit()
        db.refresh(new_item)
        return new_item

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )


def update_menu_item(
    item_id: int,
    menu: MenuItemUpdate,
    db: Session
):

    item = db.query(MenuItem).filter(
        MenuItem.id == item_id
    ).first()

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Menu item not found"
        )

    if menu.dish_code is not None:

        duplicate = db.query(MenuItem).filter(
            MenuItem.dish_code == menu.dish_code,
            MenuItem.id != item_id
        ).first()

        if duplicate:
            raise HTTPException(
                status_code=400,
                detail="Dish code already exists"
            )

    update_data = menu.model_dump(exclude_unset=True)

    try:

        for key, value in update_data.items():
            setattr(item, key, value)

        db.commit()
        db.refresh(item)

        return item

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )


def delete_menu_item(item_id: int, db: Session):

    item = db.query(MenuItem).filter(
        MenuItem.id == item_id
    ).first()

    if item is None:
        raise HTTPException(
            status_code=404,
            detail="Menu item not found"
        )

    try:

        db.delete(item)
        db.commit()

        return

    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Internal Server Error"
        )