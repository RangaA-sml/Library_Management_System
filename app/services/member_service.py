from app.repositories.member_repository import member_repository
from app.models.member import Member
from app.exceptions import ValidationError,MemberNotFoundError
class MemberService:
    def __init__(self,repository): self.repository=repository
    def validate(self,data):
        data={k:v.strip() for k,v in data.items()}; data['email']=data['email'].lower()
        if not data['name'] or not data['phone'] or '@' not in data['email'] or not data['email'].split('@')[0]: raise ValidationError('Invalid member details')
        return data
    def add_member(self,**data): return Member(**self.repository.add_member(**self.validate(data))).to_dict()
    def get_all_members(self): return self.repository.get_all_members()
    def update_member(self,member_id,**data):
        row=self.repository.update_member(member_id,**self.validate(data))
        if row is None: raise MemberNotFoundError(member_id)
        return row
    def delete_member(self,member_id):
        if not self.repository.delete_member(member_id): raise MemberNotFoundError(member_id)
        return {'deleted':True}
member_service=MemberService(member_repository)
