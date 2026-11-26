from datetime import date
from app.exceptions import ValidationError, BorrowingLimitError, DuplicateBorrowError
class Member:
    BORROWING_LIMIT=3
    LOAN_PERIOD=14
    FINE_PER_DAY=5
    def __init__(self, member_id, name, email, phone, joined_date=None, borrowed_books=None):
        if not name.strip() or '@' not in email: raise ValidationError('Invalid member')
        self.member_id,self.name,self.email,self.phone=member_id,name,email,phone
        self.joined_date=joined_date or date.today()
        self._borrowed_books=list(borrowed_books or [])
    @property
    def borrowed_books(self): return self._borrowed_books.copy()
    def can_borrow(self): return len(self._borrowed_books)<self.BORROWING_LIMIT
    def borrow_book(self, book_id):
        if book_id in self._borrowed_books: raise DuplicateBorrowError('Already borrowed')
        if not self.can_borrow(): raise BorrowingLimitError('Maximum 3 active loans')
        self._borrowed_books.append(book_id)
    def to_dict(self): return dict(member_id=self.member_id,name=self.name,email=self.email,phone=self.phone,joined_date=self.joined_date,borrowed_books=self.borrowed_books)
