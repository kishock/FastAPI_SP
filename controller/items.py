from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Item

router = APIRouter(
    prefix="/items",
    tags=["items"],
    responses={404: {"description": "Not found"}},
)

# 단순 문자열 아이템을 DB에 저장
# 예: POST /items?item=apple
@router.post("")
def create_item(item: str, db: Session = Depends(get_db)):
    new_item = Item(name=item)
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return {"message": "Item created", "id": new_item.id, "item": new_item.name}


# 아이템 ID로 조회
# 예: GET /items/1
@router.get("/{item_id}")
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(Item, item_id)
    if not item:
        # 존재하지 않는 ID 요청 시 404 반환
        raise HTTPException(status_code=404, detail="아이템을 찾을 수 없습니다.")
    return {"id": item.id, "item": item.name}


# 아이템 목록 조회
# 예: GET /items
@router.get("")
def list_items(db: Session = Depends(get_db)):
    items = db.query(Item).order_by(Item.id.asc()).all()
    return [{"id": item.id, "item": item.name} for item in items]


# 아이템 ID로 수정
# 예: PUT /items/1?item=banana
@router.put("/{item_id}")
def update_item(item_id: int, item: str, db: Session = Depends(get_db)):
    target = db.get(Item, item_id)
    if not target:
        raise HTTPException(status_code=404, detail="아이템을 찾을 수 없습니다.")
    target.name = item
    db.commit()
    db.refresh(target)
    return {"message": "Item updated", "id": target.id, "item": target.name}


# 아이템 ID로 삭제
# 예: DELETE /items/1
@router.delete("/{item_id}")
def delete_item(item_id: int, db: Session = Depends(get_db)):
    target = db.get(Item, item_id)
    if not target:
        raise HTTPException(status_code=404, detail="아이템을 찾을 수 없습니다.")
    db.delete(target)
    db.commit()
    return {"message": "Item deleted", "id": item_id}
