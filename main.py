from datetime import datetime, timezone

from fastapi import FastAPI, Depends, Request, HTTPException
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from database import engine, Base, get_db
from schemas import APIResponse, MenuItemResponse, MenuItemCreate, MenuItemUpdate
from services import (
    get_all_menu_items,
    get_menu_item_by_id,
    create_menu_item,
    update_menu_item,
    delete_menu_item
)

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Menu Item Management API")


def response_data(
    status_code: int,
    message: str,
    error,
    data,
    path: str
):
    return {
        "statusCode": status_code,
        "message": message,
        "error": error,
        "data": data,
        "path": path,
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=response_data(
            exc.status_code,
            exc.detail,
            "Not Found" if exc.status_code == 404 else "Error",
            None,
            request.url.path
        )
    )



@app.post("/menu-items")
def create(
    menu: MenuItemCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    item = create_menu_item(menu, db)

    return response_data(
        201,
        "Thêm món ăn thành công",
        None,
        MenuItemResponse.model_validate(item).model_dump(),
        request.url.path
    )


@app.get("/menu-items")
def get_all(
    request: Request,
    db: Session = Depends(get_db)
):
    items = get_all_menu_items(db)

    return response_data(
        200,
        "Lấy danh sách món ăn thành công",
        None,
        [
            MenuItemResponse.model_validate(i).model_dump()
            for i in items
        ],
        request.url.path
    )


@app.get("/menu-items/{item_id}")
def get_by_id(
    item_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    item = get_menu_item_by_id(item_id, db)

    return response_data(
        200,
        "Lấy thông tin món ăn thành công",
        None,
        MenuItemResponse.model_validate(item).model_dump(),
        request.url.path
    )

@app.put("/menu-items/{item_id}")
def update(
    item_id: int,
    menu: MenuItemUpdate,
    request: Request,
    db: Session = Depends(get_db)
):
    item = update_menu_item(item_id, menu, db)

    return response_data(
        200,
        "Cập nhật món ăn thành công",
        None,
        MenuItemResponse.model_validate(item).model_dump(),
        request.url.path
    )


@app.delete("/menu-items/{item_id}")
def delete(
    item_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    delete_menu_item(item_id, db)

    return response_data(
        200,
        "Xóa món ăn thành công",
        None,
        None,
        request.url.path
    )