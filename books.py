from fastapi import FastAPI, Body

# fastapi instance
app = FastAPI()

BOOKS = [
    {
        'title': 'Book 1',
        'author': 'Author 1',
        'category': 'Science'
    },
    {
        'title': 'Book 2',
        'author': 'Author 2',
        'category': 'Science'
    },
    {
        'title': 'Book 3',
        'author': 'Author 3',
        'category': 'Math'
    },
    {
        'title': 'Book 4',
        'author': 'Author 4',
        'category': 'Math'
    },
    {
        'title': 'Book 5',
        'author': 'Author 2',
        'category': 'Math'
    },
    {
        'title': 'Book 6',
        'author': 'Author 6',
        'category': 'History'
    },
]

@app.get("/books")
def read_all_books():
    return BOOKS

# 밑의 dynamic param때문에 상위에 두어야함
@app.get("/books/mybook")
def read_all_books():
    return {'book_title': 'My favorite book!'}

@app.get("/books/{book_title}")
def read_book(book_title: str):
    for book in BOOKS:
        if book.get('title').casefold() == book_title.casefold():
            return book


@app.get("/books/")
def read_category_by_query(category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return

@app.get("/books/{book_author}/")
def read_author_category_by_query(book_author: str, category: str):
    books_to_return = []
    for book in BOOKS:
        if book.get('author').casefold() == book_author.casefold() and \
                book.get('category').casefold() == category.casefold():
            books_to_return.append(book)
    return books_to_return


@app.post("/books/create_book")
def create_book(new_book = Body()):
    BOOKS.append(new_book)

@app.put("/books/update_book")
def update_book(updated_book = Body()):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == updated_book.get('title').casefold():
            BOOKS[i] = updated_book
            
            
@app.delete("/books/delete_book/{book_title}")
def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get('title').casefold() == book_title.casefold():
            BOOKS.pop(i)
            break # escape from the loop after finding the book