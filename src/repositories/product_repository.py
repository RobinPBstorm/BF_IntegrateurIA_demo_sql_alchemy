from sqlalchemy import select
from sqlalchemy.orm import Session
from models import Product, Category


class ProductRepository:
    __session: Session

    def __init__(self, session: Session):
        self.__session = session

    #CRUD 

    #CREATE
    def add(self, product: Product):
        self.__session.add(product)
        return product
    
    #READ
    def get_all(self):
        stmt = select(Product)

        return self.__session.scalars(stmt).all()
    #UPDATE
    # changement dans l'ojet puis commit()

    #DELETE
    def delete(self, product: Product):
            self.__session.delete(product)