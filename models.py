from sqlalchemy import Column, Integer, String
from databases import Base

class Menu(Base):
    __tablename__ = "menu"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    price = Column(Integer)
    category = Column(String)


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String)
    item_name = Column(String)
    quantity = Column(Integer)
    total_price = Column(Integer)