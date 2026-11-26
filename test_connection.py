
from datetime import date

from app.models.book import Book
from app.models.member import Member
from app.models.loan import Loan

from app.exceptions import (
    LibraryError,
    ValidationError,
    ConflictError,
    BookNotAvailableError,
    BookNotBorrowedError,
    LoanAlreadyReturnedError
)


def borrow_book(
    loan_id: int,
    book: Book,
    member: Member,
    issue_date: date | None = None
):
    if not book.is_available():
        raise BookNotAvailableError()

    loan = Loan(
        loan_id,
        book,
        member,
        issue_date
    )

    member.borrow_book(book.book_id)
    book.issue_book()

    print("Book borrowed successfully!")

    return loan


def return_book(
    loan: Loan,
    return_date: date | None = None
):
    book = loan.book
    member = loan.member

    actual_return_date = (
        return_date if return_date is not None
        else date.today()
    )

    if loan.is_returned():
        raise LoanAlreadyReturnedError()

    if actual_return_date < loan.issue_date:
        raise ValidationError("Invalid return date.")

    if book.book_id not in member.borrowed_books:
        raise BookNotBorrowedError()

    if book.available_copies >= book.total_copies:
        raise ConflictError(
            "All copies are already available."
        )

    member.return_book(book.book_id)
    book.return_book()

    fine = loan.return_loan(actual_return_date)

    print("Book returned successfully!")
    print("Fine amount: Rs.", fine)

    return fine


def display_details(
    book: Book,
    member: Member,
    loan: Loan
):
    print("\nBook details:")
    print(book)

    print("\nMember details:")
    print(member)

    print("\nLoan details:")
    print(loan.to_dict())


def main():

    book = Book(
        101,
        "Python Programming",
        "John",
        "Programming",
        5
    )

    member = Member(
        1001,
        "Arun",
        "arun@example.com",
        "9876543210"
    )

    try:
        print("===== BORROWING BOOK =====")

        loan = borrow_book(
            5001,
            book,
            member,
            date(2026, 12, 1)
        )

        display_details(book, member, loan)

    except LibraryError as e:
        print(f"{type(e).__name__}: {e}")
        return

    print("\n===== DUPLICATE BORROWING =====")

    try:
        borrow_book(
            5002,
            book,
            member,
            date(2026, 12, 1)
        )

    except LibraryError as e:
        print(f"{type(e).__name__}: {e}")

    print("\n===== RETURNING BOOK =====")

    try:
        return_book(
            loan,
            date(2026, 12, 20)
        )

        display_details(book, member, loan)

    except LibraryError as e:
        print(f"{type(e).__name__}: {e}")

    print("\n===== DUPLICATE RETURN =====")

    try:
        return_book(
            loan,
            date(2026, 12, 20)
        )

    except LibraryError as e:
        print(f"{type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
