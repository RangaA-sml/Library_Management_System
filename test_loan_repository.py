
from datetime import date, timedelta
from uuid import uuid4

from app.database import db

from app.repositories.loan_repository import (
    loan_repository
)


class TestRollback(Exception):
    pass


def main():

    try:

        with db.get_cursor() as cursor:

            print("===== CREATE TEST BOOK =====")

            cursor.execute("""
                INSERT INTO books (
                    title,
                    author,
                    category,
                    total_copies,
                    available_copies
                )
                VALUES (%s, %s, %s, %s, %s)
                RETURNING *;
            """, (
                "Test Python Book",
                "Test Author",
                "Programming",
                5,
                5
            ))

            book = cursor.fetchone()

            book_id = book["book_id"]

            print(book)

            print("\n===== CREATE TEST MEMBER =====")

            cursor.execute("""
                INSERT INTO members (
                    name,
                    email,
                    phone
                )
                VALUES (%s, %s, %s)
                RETURNING *;
            """, (
                "Test Member",
                f"test_{uuid4().hex}@example.com",
                "9876543210"
            ))

            member = cursor.fetchone()

            member_id = member["member_id"]

            print(member)

            print("\n===== LOCK RECORDS =====")

            loan_repository.lock_member(
                cursor,
                member_id
            )

            loan_repository.lock_book(
                cursor,
                book_id
            )

            print("\n===== ACTIVE LOAN COUNT =====")

            count = loan_repository.count_active_loans(
                cursor,
                member_id
            )

            print("Before borrowing:", count)

            assert count == 0

            today = date.today()

            issue_date = today - timedelta(days=19)

            due_date = issue_date + timedelta(days=14)

            print("\n===== CREATE LOAN =====")

            loan = loan_repository.create_loan(
                cursor,
                book_id,
                member_id,
                issue_date,
                due_date,
                5
            )

            loan_id = loan["loan_id"]

            print(loan)

            updated_book = (
                loan_repository.decrease_available_copies(
                    cursor,
                    book_id
                )
            )

            assert updated_book is not None

            assert updated_book["available_copies"] == 4

            print(
                "Available copies:",
                updated_book["available_copies"]
            )

            count = loan_repository.count_active_loans(
                cursor,
                member_id
            )

            assert count == 1

            print("After borrowing:", count)

            print("\n===== CHECK DUPLICATE LOAN =====")

            existing_loan = (
                loan_repository.get_active_loan(
                    cursor,
                    member_id,
                    book_id
                )
            )

            assert existing_loan is not None

            print("Active loan found:", existing_loan)

            print("\n===== RETURN LOAN =====")

            locked_loan = loan_repository.lock_loan(
                cursor,
                loan_id
            )

            assert locked_loan is not None

            return_date = today

            overdue_days = max(
                0,
                (return_date - due_date).days
            )

            fine_amount = overdue_days * 5

            returned_loan = loan_repository.return_loan(
                cursor,
                loan_id,
                return_date,
                fine_amount
            )

            assert returned_loan is not None

            assert returned_loan["fine_amount"] == 25

            print(returned_loan)

            print("Overdue days:", overdue_days)

            print("Fine amount: Rs.", fine_amount)

            updated_book = (
                loan_repository.increase_available_copies(
                    cursor,
                    book_id
                )
            )

            assert updated_book is not None

            assert updated_book["available_copies"] == 5

            print(
                "Available copies:",
                updated_book["available_copies"]
            )

            count = loan_repository.count_active_loans(
                cursor,
                member_id
            )

            assert count == 0

            print("After returning:", count)

            print("\n===== CHECK DUPLICATE RETURN =====")

            duplicate_return = loan_repository.return_loan(
                cursor,
                loan_id,
                return_date,
                fine_amount
            )

            assert duplicate_return is None

            print("Duplicate return prevented.")

            print("\nAll repository checks passed!")

            # Intentionally trigger rollback
            # so test records are not saved.

            raise TestRollback()

    except TestRollback:

        print("\nTest transaction rolled back.")

        print("No test records were permanently saved.")


if __name__ == "__main__":

    main()
