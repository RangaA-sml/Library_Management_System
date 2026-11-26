from app.exceptions import ValidationError, BookNotAvailableError, ConflictError
class Book:
    def __init__(self, book_id, title, author, category, total_copies, available_copies=None):
        self.book_id, self.title, self.author, self.category = book_id,title,author,category
        self.total_copies=total_copies
        self._available_copies=total_copies if available_copies is None else available_copies
        if total_copies <= 0 or not 0 <= self._available_copies <= total_copies: raise ValidationError('Invalid stock')
    @property
    def available_copies(self): return self._available_copies
    def is_available(self): return self.available_copies > 0
    def issue_book(self):
        if not self.is_available(): raise BookNotAvailableError('Book unavailable')
        self._available_copies-=1
    def return_book(self):
        if self.available_copies >= self.total_copies: raise ConflictError('Stock already full')
        self._available_copies+=1
    def to_dict(self): return dict(book_id=self.book_id,title=self.title,author=self.author,category=self.category,total_copies=self.total_copies,available_copies=self.available_copies)
