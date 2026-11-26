from fastapi import APIRouter
from app.schemas.member_schema import MemberInput
from app.services.member_service import member_service as service
router=APIRouter(prefix='/api/members',tags=['members'])
@router.get('')
def list_records(): return service.get_all_members()
@router.post('',status_code=201)
def create(data:MemberInput): return service.add_member(**data.model_dump())
@router.put('/{record_id}')
def update(record_id:int,data:MemberInput): return service.update_member(record_id,**data.model_dump())
@router.delete('/{record_id}')
def delete(record_id:int): return service.delete_member(record_id)
