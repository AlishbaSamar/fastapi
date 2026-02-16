from fastapi import FastAPI, status, HTTPException


from pydantic import BaseModel

books = [
    {
        "id":1,
        "title":"The Alchemist",
        "author":"John Herbert",
        "publish_date":"1900-01-01"
    },
     {
        "id":2,
        "title":"The Sociology",
        "author":"Max Weber",
        "publish_date":"1979-04-02"
    },
     {
        "id":3,
        "title":"The Mistery",
        "author":"Mandela",
        "publish_date":"1955-07-07"
    },
     {
        "id":4,
        "title":"The White Tiger",
        "author":"Aravinf Adiga",
        "publish_date":"2000-02-12"
    }
]

app = FastAPI()
@app.get("/book")
def get_book():
    return books

@app.get("/book/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book['id'] == book_id:
          return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= "Book Not Found")
class Book(BaseModel):
    id:int
    title:str
    author:str
    publish_date:str

@app.post("/book")
def create_book(book:Book):
    new_book = book.dict() 
    books.append(new_book)
    return new_book
class BookUpdate(BaseModel):
    title:str
    author:str
    publish_date:str
@app.put("/book/{book_id}")
def update_book(book_id: int, book_update: BookUpdate):
    for book in books:
        if book['id'] == book_id:
            book['title'] = book_update.title
            book['author'] = book_update.author
            book['publish_date'] = book_update.publish_date
            return book   # ✅ return updated book

    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book Not Found"
    )
@app.delete("/book/{book}")
def delete_book(book_id: int):
    for book in books:
        if book['id'] == book_id:
            books.remove(book)
            return {"Message" : "Book Deleted"}
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Book Not Found"
    )