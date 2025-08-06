from pymongo import MongoClient
from bson.objectid import ObjectId

class UserDAO:
    def __init__(self, db_url="mongodb://localhost:27017/", db_name="testdb"):
        self.client = MongoClient(db_url)
        self.db = self.client[db_name]
        self.collection = self.db["users"]

    def create_user(self, user_data):
        return self.collection.insert_one(user_data).inserted_id

    def get_user(self, user_id):
        return self.collection.find_one({"_id": ObjectId(user_id)})

    def update_user(self, user_id, data):
        return self.collection.update_one({"_id": ObjectId(user_id)}, {"$set": data})

    def delete_user(self, user_id):
        return self.collection.delete_one({"_id": ObjectId(user_id)})

    def list_users(self):
        return list(self.collection.find())