from fastapi import FastAPI

app = FastAPI()
books = [
    {"id": 1, "title": "Python Basic", "quantity": 12},
    {"id": 2, "title": "FastAPI Beginner", "quantity": 3},
    {"id": 3, "title": "Clean Code", "quantity": 5},
    {"id": 4, "title": "Database Design", "quantity": 0},
    {"id": 5, "title": "Web API Design", "quantity": 20}
]


@app.get("/get_quantity")
def get_quantity_books():
    resul = []
    for book in books:
        if book['quantity'] <= 5:
            resul.append(book)
    if not resul:
        return {
            "message": "Không có sách nào sắp hết hàng",
            "data": []
        }
    return resul
