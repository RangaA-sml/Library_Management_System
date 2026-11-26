from fastapi import APIRouter
from app.schemas.loan_schema import LoanInput
from app.services.loan_service import loan_service
router=APIRouter(prefix='/api/loans',tags=['loans'])
@router.get('')
def list_loans(): return loan_service.get_all_loans()
@router.post('',status_code=201)
def borrow(data:LoanInput): return loan_service.borrow(**data.model_dump())
@router.post('/{loan_id}/return')
def return_book(loan_id:int): return loan_service.return_book(loan_id)
