from pymongo import MongoClient
from dotenv import load_dotenv
import os
import sys

#separacion de  resposabilidades, SOLID: Single Responsibility Principle

load_dotenv()
url = os.getenv("mongo_uri")
db = None

def connect_to_db():
    global db
    if (db is not None):
        return db
    
    print("Connecting to MongoDB...")
    client = MongoClient(url,
        maxPoolSize=1, # Limita el número máximo de conexiones en el pool a 1
    )
    print("Connected to MongoDB")
    db = client['calidad_ambiente']
    return db

sys.modules[__name__].connect_to_db = connect_to_db