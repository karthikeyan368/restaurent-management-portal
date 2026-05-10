from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

import models
import schemas

from databases import engine, SessionLocal

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


models.Base.metadata.create_all(bind=engine)

# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@app.get("/")
def home():
    return {"message": "Restaurant Portal Running"}



@app.post("/login")
def login(username: str, password: str):

    if username == "admin" and password == "admin123":
        return {"message": "Login successful"}

    return {"message": "Invalid credentials"}



@app.post("/menu")
def add_menu(item: schemas.MenuCreate, db: Session = Depends(get_db)):

    menu_item = models.Menu(
        name=item.name,
        price=item.price,
        category=item.category
    )

    db.add(menu_item)
    db.commit()

    return {"message": "Menu item added"}



@app.get("/menu")
def get_menu(db: Session = Depends(get_db)):

    return db.query(models.Menu).all()



@app.delete("/menu/{item_id}")
def delete_menu(item_id: int, db: Session = Depends(get_db)):

    item = db.query(models.Menu).filter(models.Menu.id == item_id).first()

    if item:
        db.delete(item)
        db.commit()
        return {"message": "Deleted"}

    return {"message": "Item not found"}



@app.post("/orders")
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):

    new_order = models.Order(
        customer_name=order.customer_name,
        item_name=order.item_name,
        quantity=order.quantity,
        total_price=order.total_price
    )

    db.add(new_order)
    db.commit()

    return {"message": "Order created"}



@app.get("/orders")
def get_orders(db: Session = Depends(get_db)):

    return db.query(models.Order).all()


@app.get("/menu/search")
def search_menu(name: str, db: Session = Depends(get_db)):

    return db.query(models.Menu).filter(
        models.Menu.name.contains(name)
    ).all()



@app.get("/dashboard")
def dashboard(db: Session = Depends(get_db)):

    total_items = db.query(models.Menu).count()

    total_orders = db.query(models.Order).count()

    orders = db.query(models.Order).all()

    revenue = sum(order.total_price for order in orders)

    return {
        "total_items": total_items,
        "total_orders": total_orders,
        "total_revenue": revenue
    }