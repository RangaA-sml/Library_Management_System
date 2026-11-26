class LibraryError(Exception): pass
class ValidationError(LibraryError): pass
class NotFoundError(LibraryError): pass
class ConflictError(LibraryError): pass
class DatabaseError(LibraryError): pass
class BookNotFoundError(NotFoundError):
    def __init__(self, book_id): super().__init__(f'Book with ID {book_id} was not found.')
class MemberNotFoundError(NotFoundError):
    def __init__(self, member_id): super().__init__(f'Member with ID {member_id} was not found.')
class LoanNotFoundError(NotFoundError):
    def __init__(self, loan_id): super().__init__(f'Loan with ID {loan_id} was not found.')
class BookNotAvailableError(ConflictError): pass
class BorrowingLimitError(ConflictError): pass
class DuplicateBorrowError(ConflictError): pass
class LoanAlreadyReturnedError(ConflictError): pass
class DuplicateEmailError(ConflictError): pass
