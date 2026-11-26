# Library Management System
Python 3.10+, FastAPI, Psycopg 3, PostgreSQL, vanilla HTML/CSS/JS.

## Windows local setup
1. Extract into a new folder (keep your previous project as a backup).
2. Create `library_db` in pgAdmin if it does not exist. Run `sql/schema.sql` in that database's Query Tool. Existing compatible tables and records are preserved.
3. In PowerShell from the extracted project root:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```
4. Edit `.env` with your PostgreSQL password and connection details.
5. Start the server: `python -m uvicorn app.main:app --reload`
6. Open http://127.0.0.1:8000/ for the web page or http://127.0.0.1:8000/docs for Swagger.

## Architecture
Browser -> FastAPI routers -> Pydantic input schemas -> services -> repositories -> database -> PostgreSQL. Models encapsulate stock, borrowing and fine behavior. Loan operations share a transaction and lock member then book then loan rows. Exceptions become HTTP errors. The web page uses fetch and safe text rendering.

## Smoke test
Add a book with 2 copies, register a member, borrow the book, check available stock is 1, return the loan, check stock is 2. Try duplicate borrowing and a fourth active loan; both should fail. Deleting records with any loan history is prohibited. Fine totals represent assessed fines, not payments.

## Limitations
Local learning application; no authentication or authorization. Do not expose it publicly. Email validation is basic. This is a consolidated version of the tutorial, not a drop-in replacement for every earlier test or repository method. Docker packaging is the next phase. Database integration requires a running PostgreSQL server.

## Preloaded catalog
`sql/schema.sql` now creates the tables and seeds 150 titles across 10 categories (2–8 copies each). For an existing database, run only `sql/seed_books.sql` in pgAdmin Query Tool, then refresh the web page. The seed skips matching title/author pairs (case-insensitive, ignoring outer whitespace), preserves existing inventory and does not delete records. A fresh database receives exactly 150 titles; an existing database may contain more.
