from app.models.book import Book
from app.repositories.book_repository import book_repository
from app.exceptions import ValidationError,BookNotFoundError,ConflictError
class BookService:
    def __init__(self,repository): self.repository=repository
    def validate(self,data):
        for key,limit in [('title',255),('author',150),('category',100)]:
            data[key]=data[key].strip()
            if not 1<=len(data[key])<=limit: raise ValidationError(f'Invalid {key}')
        if not 1<=data['total_copies']<=2147483647: raise ValidationError('Invalid total copies')
        return data
    def add_book(self,**data): return Book(**self.repository.add_book(**self.validate(data))).to_dict()
    def get_all_books(self): return [Book(**r).to_dict() for r in self.repository.get_all_books()]
    def get_book_by_id(self,book_id):
        row=self.repository.get_book_by_id(book_id)
        if row is None: raise BookNotFoundError(book_id)
        return Book(**row).to_dict()
    def update_book(self,book_id,**data):
        row=self.repository.update_book(book_id,**self.validate(data))
        if row is None:
            self.get_book_by_id(book_id)
            raise ConflictError('Total copies cannot be below borrowed copies')
        return Book(**row).to_dict()
    def delete_book(self,book_id):
        if not self.repository.delete_book(book_id): raise BookNotFoundError(book_id)
        return {'deleted':True}
book_service=BookService(book_repository)
