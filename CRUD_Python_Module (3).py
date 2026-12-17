# Example Python Code to Insert a Document 

from pymongo import MongoClient 
from bson.objectid import ObjectId 

class AnimalShelter(object): 
    """ CRUD operations for Animal collection in MongoDB """ 

    def __init__(self, username, password):
        # Initializing the MongoClient. This helps to access the MongoDB 
        # databases and collections. This is hard-wired to use the aac 
        # database, the animals collection, and the aac user. 
        # 
        # You must edit the password below for your environment. 
        # 
        # Connection Variables 
        # 
               
        USER = username
        PASS = password
        HOST = 'localhost'
        PORT = 27017
        DB = 'aac'
        COL = 'animals'
        
              # Initialize Connection
        self.client = MongoClient(
            host=HOST,
            port=PORT,
            username=USER,
            password=PASS,
            authSource='aac'
        )

        self.database = self.client[DB]
        self.collection = self.database[COL]
    def create(self, data):
        try:
            if not isinstance(data, dict) or not data:
                return False

            result = self.collection.insert_one(data)
            return result.acknowledged

        except Exception as e:
            print("Error creating document:", e)
            return False
        
    # Read method to implement the R in CRUD.
    def read(self, query):
        try:
            if not isinstance(query, dict):
                return []

            results = self.collection.find(query)
            return list(results)

        except Exception as e:
            print("Error reading documents:", e)
            return []

    # Update method to implement the U in CRUD.
    def update(self, query, data):
        try:
            if not isinstance(query, dict) or not query:
                return 0

            if not isinstance(data, dict) or not data:
                return 0

            result = self.collection.update_many(query, data)
            return result.modified_count

        except Exception as e:
            print("Error updating documents:", e)
            return 0

    # Delete method to implement the D in CRUD.
    def delete(self, query):
        try:
            if not isinstance(query, dict) or not query:
                return 0

            result = self.collection.delete_many(query)
            return result.deleted_count

        except Exception as e:
            print("Error deleting documents:", e)
            return 0