from datetime import date,timedelta
from app.exceptions import ValidationError,LoanAlreadyReturnedError
class Loan:
    def __init__(self, loan_id, book, member, issue_date=None, due_date=None, fine_per_day=None, return_date=None):
        self.loan_id,self.book,self.member=loan_id,book,member
        self.issue_date=issue_date or date.today()
        self.due_date=due_date or self.issue_date+timedelta(days=member.LOAN_PERIOD)
        self.fine_per_day=member.FINE_PER_DAY if fine_per_day is None else fine_per_day
        self.return_date=return_date
    def calculate_fine(self, current_date=None): return max(0,((self.return_date or current_date or date.today())-self.due_date).days)*self.fine_per_day
    def return_loan(self, return_date=None):
        if self.return_date: raise LoanAlreadyReturnedError('Already returned')
        actual=return_date or date.today()
        if actual<self.issue_date: raise ValidationError('Invalid return date')
        self.return_date=actual
        return self.calculate_fine()
