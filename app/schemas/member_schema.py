from pydantic import BaseModel,Field
class MemberInput(BaseModel):
    name:str=Field(min_length=1,max_length=150)
    email:str=Field(min_length=3,max_length=255)
    phone:str=Field(min_length=1,max_length=20)
