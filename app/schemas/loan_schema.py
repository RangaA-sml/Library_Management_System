from pydantic import BaseModel,Field
class LoanInput(BaseModel):
    book_id:int=Field(gt=0,le=2147483647)
    member_id:int=Field(gt=0,le=2147483647)
