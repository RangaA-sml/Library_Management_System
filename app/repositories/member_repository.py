from app.database import db
class MemberRepository:
    def add_member(self,name,email,phone):
        with db.get_cursor() as c:
            c.execute('INSERT INTO members(name,email,phone) VALUES (%s,%s,%s) RETURNING *',(name,email,phone)); return c.fetchone()
    def get_all_members(self):
        with db.get_cursor() as c:
            c.execute('SELECT * FROM members ORDER BY member_id'); return c.fetchall()
    def get_member_by_id(self,member_id):
        with db.get_cursor() as c:
            c.execute('SELECT * FROM members WHERE member_id=%s',(member_id,)); return c.fetchone()
    def update_member(self,member_id,name,email,phone):
        with db.get_cursor() as c:
            c.execute('UPDATE members SET name=%s,email=%s,phone=%s WHERE member_id=%s RETURNING *',(name,email,phone,member_id)); return c.fetchone()
    def delete_member(self,member_id):
        with db.get_cursor() as c:
            c.execute('DELETE FROM members WHERE member_id=%s RETURNING member_id',(member_id,)); return c.fetchone() is not None
member_repository=MemberRepository()
