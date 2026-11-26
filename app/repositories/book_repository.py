from app.database import db
class BookRepository:
    def add_book(self,title,author,category,total_copies):
        with db.get_cursor() as c:
            c.execute('INSERT INTO books(title,author,category,total_copies,available_copies) VALUES (%s,%s,%s,%s,%s) RETURNING *',(title,author,category,total_copies,total_copies)); return c.fetchone()
    def get_all_books(self):
        with db.get_cursor() as c:
            c.execute('SELECT * FROM books ORDER BY book_id'); return c.fetchall()
    def get_book_by_id(self,book_id):
        with db.get_cursor() as c:
            c.execute('SELECT * FROM books WHERE book_id=%s',(book_id,)); return c.fetchone()
    def update_book(self,book_id,title,author,category,total_copies):
        with db.get_cursor() as c:
            c.execute('UPDATE books SET title=%s,author=%s,category=%s,available_copies=%s-(total_copies-available_copies),total_copies=%s WHERE book_id=%s AND %s>=total_copies-available_copies RETURNING *',(title,author,category,total_copies,total_copies,book_id,total_copies)); return c.fetchone()
    def delete_book(self,book_id):
        with db.get_cursor() as c:
            c.execute('DELETE FROM books WHERE book_id=%s RETURNING book_id',(book_id,)); return c.fetchone() is not None
book_repository=BookRepository()
