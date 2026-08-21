from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
import os

# lire .env et transforme les constantes en vaiable d'environnement
load_dotenv() 

engine = create_engine(os.getenv('DB_URL'))

def GetSession():
    return sessionmaker(bind=engine)()