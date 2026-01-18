from pymongo import MongoClient

MONGO_URI = "mongodb://localhost:27017/"
DB_NAME = "ai_lost_found_db"

def get_database():
    """Returns the MongoDB database object."""
    client = MongoClient(MONGO_URI)
    return client[DB_NAME]

db = get_database()
items_collection = db["items"]