import os
import pymongo
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.env'))

MONGODB_URI = os.getenv('MONGODB_URI', 'mongodb+srv://krishnadarapaneni85_db_user:KRISHNA%40681d@cluster0.63tdiai.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0')
MONGODB_NAME = os.getenv('MONGODB_NAME', 'freelance_marketplace')

client = None
db = None

def get_db():
    global client, db
    if db is None:
        client = pymongo.MongoClient(MONGODB_URI)
        db = client[MONGODB_NAME]
    return db

def get_collection(name):
    database = get_db()
    return database[name]
