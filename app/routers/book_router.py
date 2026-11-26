from fastapi import APIRouter
from app.schemas.book_schema import BookInput
from app.services.book_service import book_service as service
router=APIRouter(prefix='/api/books',tags=['books'])
@router.get('')
def list_records(): return service.get_all_books()
@router.post('',status_code=201)
def create(data:BookInput): return service.add_book(**data.model_dump())
@router.put('/{record_id}')
def update(record_id:int,data:BookInput): return service.update_book(record_id,**data.model_dump())
@router.delete('/{record_id}')
def delete(record_id:int): return service.delete_book(record_id)
