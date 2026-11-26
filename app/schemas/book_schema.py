from pydantic import BaseModel,Field
class BookInput(BaseModel):
    title:str=Field(min_length=1,max_length=255)
    author:str=Field(min_length=1,max_length=150)
    category:str=Field(min_length=1,max_length=100)
    total_copies:int=Field(gt=0,le=2147483647,strict=True)
