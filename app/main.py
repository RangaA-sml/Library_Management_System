from pathlib import Path
import psycopg
from fastapi import FastAPI,Request
from fastapi.responses import JSONResponse,FileResponse
from fastapi.staticfiles import StaticFiles
from app.exceptions import LibraryError,NotFoundError,ConflictError,ValidationError
from app.routers import book_router,member_router,loan_router
app=FastAPI(title='Library Management System')
for router in (book_router.router,member_router.router,loan_router.router): app.include_router(router)
@app.exception_handler(LibraryError)
def library_error(request:Request,exc:LibraryError):
    return JSONResponse(status_code=404 if isinstance(exc,NotFoundError) else 409 if isinstance(exc,ConflictError) else 400 if isinstance(exc,ValidationError) else 500,content={'detail':str(exc)})
@app.exception_handler(psycopg.Error)
def database_error(request:Request,exc:psycopg.Error):
    if isinstance(exc,psycopg.errors.UniqueViolation): return JSONResponse(status_code=409,content={'detail':'Duplicate email or active loan'})
    if isinstance(exc,psycopg.errors.ForeignKeyViolation): return JSONResponse(status_code=409,content={'detail':'Cannot delete records with loan history'})
    return JSONResponse(status_code=500,content={'detail':'Database operation failed. Check server configuration.'})
static=Path(__file__).parent/'static'
app.mount('/static',StaticFiles(directory=static),name='static')
@app.get('/',include_in_schema=False)
def home(): return FileResponse(static/'index.html')
