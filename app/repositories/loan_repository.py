from app.database import db
class LoanRepository:
    def lock_member(self,c,member_id):
        c.execute('SELECT * FROM members WHERE member_id=%s FOR UPDATE',(member_id,)); return c.fetchone()
    def lock_book(self,c,book_id):
        c.execute('SELECT * FROM books WHERE book_id=%s FOR UPDATE',(book_id,)); return c.fetchone()
    def lock_loan(self,c,loan_id):
        c.execute('SELECT * FROM loans WHERE loan_id=%s FOR UPDATE',(loan_id,)); return c.fetchone()
    def active_books(self,c,member_id):
        c.execute('SELECT book_id FROM loans WHERE member_id=%s AND return_date IS NULL',(member_id,)); return [r['book_id'] for r in c.fetchall()]
    def create_loan(self,c,book_id,member_id,issue_date,due_date,fine_per_day):
        c.execute('INSERT INTO loans(book_id,member_id,issue_date,due_date,fine_per_day) VALUES (%s,%s,%s,%s,%s) RETURNING *',(book_id,member_id,issue_date,due_date,fine_per_day)); return c.fetchone()
    def set_stock(self,c,book):
        c.execute('UPDATE books SET available_copies=%s WHERE book_id=%s',(book.available_copies,book.book_id))
    def return_loan(self,c,loan_id,return_date,fine_amount):
        c.execute('UPDATE loans SET return_date=%s,fine_amount=%s WHERE loan_id=%s AND return_date IS NULL RETURNING *',(return_date,fine_amount,loan_id)); return c.fetchone()
    def get_all_loans(self):
        with db.get_cursor() as c:
            c.execute("""SELECT l.*,b.title AS book_title,m.name AS member_name,CASE WHEN return_date IS NOT NULL THEN 'Returned' WHEN due_date<CURRENT_DATE THEN 'Overdue' ELSE 'Active' END AS status,CASE WHEN return_date IS NOT NULL THEN fine_amount ELSE GREATEST(0,CURRENT_DATE-due_date)*fine_per_day END AS current_fine FROM loans l JOIN books b USING(book_id) JOIN members m USING(member_id) ORDER BY loan_id DESC"""); return c.fetchall()
loan_repository=LoanRepository()
