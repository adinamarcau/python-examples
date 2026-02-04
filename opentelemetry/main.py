from fastapi import FastAPI
from fastapi.responses import JSONResponse
import logging

app = FastAPI()
book_list:list = []

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.get("/")
async def root():
    return {"message": "Hello World"}

#curl -X POST http://127.0.0.1:8000/add/libro1
@app.post("/add/{book}")
async def add_book(book:str):
    logger.info(f"Saving book {book}")
    content=book_list.append(book)
    #return JSONResponse(content=content, status_code=201, headers={"Custom-Header": "Example"})
    return "ok"
#curl -X GET http://127.0.0.1:8000/books
@app.get("/books")
async def get_books():
    logger.info("Getting books")
    return book_list