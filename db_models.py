# from sqlalchemy import Column, Integer, String, Float
# from sqlalchemy.ext.declarative import declarative_base
# Base=declarative_base() 

# class Product(Base):
#     __tablename__ = "product"
    
#     id = Column(Integer, primary_key=True, index=True)
#     name = Column(String(255))
#     price = Column(Float)
#     description = Column(String(500))
#     quantity = Column(Integer)

from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

class Product(Base):
    __tablename__ = "product"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255))
    price = Column(Float)
    description = Column(String(500))
    quantity = Column(Integer)