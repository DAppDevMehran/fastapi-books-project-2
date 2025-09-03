from typing import Optional
from fastapi import FastAPI, HTTPException, Path, Query
from pydantic import BaseModel, Field
from starlette import status

app = FastAPI()

class Book:
  id: int
  title: str
  author: str
  description: str
  rating: int
  published_date: int

  def __init__(self, id, title, author, description, rating, published_date):
    self.id = id
    self.title = title
    self.author = author
    self.description = description
    self.rating = rating
    self.published_date = published_date



class BookRequest(BaseModel):
  id: Optional[int] = Field(description='ID is not needed on create', default=None)
  title: str = Field(min_length=3)
  author: str = Field(min_length=1)
  description: str = Field(min_length=3)
  rating: int = Field(gt=0, lt=100)
  published_date: int = Field(gt=1000, lt=2020)

  model_config = {
    "json_schema_extra": {
      "example": {
        "title": "a new book",
        'author': "mehran",
        "description": "a new description",
        "rating": 0,
        "published_date": 2000
      }
    }
  }



BOOKS = [
  Book(1, 'Lord Of The Rings', 'GR Talkin', 'Fantastic book and has big fights', 5, 1995),
  Book(2, 'Lolita', 'Vladimir Nabakov', 'about a girl and her step father', 4, 1950),
  Book(3, 'Gone With The Wind ', 'GR Talkin', 'Fantastic book and has big fights', 5, 1995),
  Book(4, '1984', 'George Orwell', 'A dystopian novel about surveillance and control', 5, 1949),
  Book(5, 'To Kill a Mockingbird', 'Harper Lee', 'Story about justice, race, and childhood in the American South', 5, 1960),
  Book(6, 'The Great Gatsby', 'F. Scott Fitzgerald', 'A tragic love story set in the Jazz Age', 4, 1925),
  Book(7, 'Moby-Dick', 'Herman Melville', 'The quest for vengeance against the white whale', 4, 1851),
  Book(8, 'Pride and Prejudice', 'Jane Austen', 'A witty romance about manners and marriage', 5, 1813),
  Book(9, 'The Catcher in the Rye', 'J.D. Salinger', 'A teenager’s journey through alienation and identity', 4, 1951),
  Book(10, 'Brave New World', 'Aldous Huxley', 'A futuristic society shaped by technology and control', 5, 1932),
  Book(11, 'The Hobbit', 'J.R.R. Tolkien', 'Adventure of Bilbo Baggins with dwarves and a dragon', 5, 1937),
  Book(12, 'War and Peace', 'Leo Tolstoy', 'Epic novel of Russian society during the Napoleonic wars', 5, 1869),
  Book(13, 'Crime and Punishment', 'Fyodor Dostoevsky', 'Psychological drama of guilt and redemption', 5, 1866)
]



@app.get('/books/', status_code=status.HTTP_200_OK)
async def read_all_books():
  return BOOKS

@app.get('/books/{book_id}/', status_code=status.HTTP_200_OK)
async def read_book(book_id: int = Path(gt=0)):
  for book in BOOKS:
    if book.id == book_id:
      return book
  
  raise HTTPException(status_code=404, detail='Item not found')
    
@app.delete('/books/{book_id}/', status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int = Path(gt=0)):
  book_changed = False
  for i in range(len(BOOKS)):
    if BOOKS[i].id == book_id:
      BOOKS.pop(i)
      book_changed = True
      break
  if not book_changed:
    raise HTTPException(status_code=404, detail='Item not found')

@app.get('/books', status_code=status.HTTP_200_OK)
async def read_book_by_rating(rating: int = Query(gt=0, lt=6)):
  books_to_return = []
  for book in BOOKS:
    if book.rating == rating:
      books_to_return.append(book)

  return books_to_return

@app.get('/books/publish/', status_code=status.HTTP_200_OK)
async def read_books_by_publish_date(publish: int = Query(gt=1000, lt=2020)):
  books_to_return = []
  for book in BOOKS:
    if book.published_date == publish:
      books_to_return.append(book)

  return books_to_return

@app.post('/create-book', status_code=status.HTTP_201_CREATED)
async def create_book(book_request: BookRequest):
  new_book = Book(**book_request.model_dump())
  BOOKS.append(find_book_id(new_book))

def find_book_id(book: Book):
  book.id = 1 if len(BOOKS) == 0 else BOOKS[-1].id + 1
  return book

@app.put('/books/update_book', status_code=status.HTTP_204_NO_CONTENT)
async def update_book(book_request: BookRequest): 
  book_changed = False
  for i in range(len(BOOKS)):
    if BOOKS[i].id == book_request.id:
      BOOKS[i] = Book(**book_request.model_dump())
      book_changed = True
      break
  if not book_changed: 
    raise HTTPException(status_code=404, detail="Item not found")
  

  