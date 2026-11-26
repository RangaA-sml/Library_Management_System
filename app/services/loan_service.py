from app.database import db
from app.models.book import Book
from app.models.member import Member
from app.models.loan import Loan
from app.repositories.loan_repository import loan_repository
from app.exceptions import BookNotFoundError,MemberNotFoundError,LoanNotFoundError
class LoanService:
    def __init__(self,repository): self.repository=repository
    def borrow(self,book_id,member_id):
        r=self.repository
        with db.get_cursor() as c:
            m=r.lock_member(c,member_id)
            if not m: raise MemberNotFoundError(member_id)
            b=r.lock_book(c,book_id)
            if not b: raise BookNotFoundError(book_id)
            member=Member(**m,borrowed_books=r.active_books(c,member_id)); book=Book(**b)
            member.borrow_book(book_id); book.issue_book(); loan=Loan(None,book,member)
            result=r.create_loan(c,book_id,member_id,loan.issue_date,loan.due_date,loan.fine_per_day)
            r.set_stock(c,book); return result
    def return_book(self,loan_id):
        r=self.repository
        with db.get_cursor() as c:
            c.execute('SELECT member_id,book_id FROM loans WHERE loan_id=%s',(loan_id,)); ids=c.fetchone()
            if not ids: raise LoanNotFoundError(loan_id)
            member=Member(**r.lock_member(c,ids['member_id'])); book=Book(**r.lock_book(c,ids['book_id']))
            row=r.lock_loan(c,loan_id)
            loan=Loan(loan_id,book,member,row['issue_date'],row['due_date'],row['fine_per_day'],row['return_date'])
            fine=loan.return_loan(); book.return_book()
            result=r.return_loan(c,loan_id,loan.return_date,fine); r.set_stock(c,book); return result
    def get_all_loans(self): return self.repository.get_all_loans()
loan_service=LoanService(loan_repository)
