from bson.objectid import ObjectId

class MovieDAO:

    def __init__(self, collection):
        self.collection = collection
        
    def create_movie(self, data: dict):
        return self.collection.insert_one(data).inserted_id

    def get_movie(self, movie_id: str):
        return self.collection.find_one({"_id": ObjectId(movie_id)})

    def list_movies(self):
        return list(self.collection.find())
    
    def update_movie(self, movie_id: str, data: dict):
        return self.collection.update_one({"_id": ObjectId(movie_id)}, {"$set": data})

    def delete_movie(self, movie_id: str):
        return self.collection.delete_one({"_id": ObjectId(movie_id)})
    
    def delete_all_movies(self):
        return self.collection.drop()
