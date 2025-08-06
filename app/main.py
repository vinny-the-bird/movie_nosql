from dao.movie_dao import MovieDAO
from db.mongo_client import get_collection

def main():
    collection = get_collection("movies")
    dao = MovieDAO(collection)

    dao.delete_all_movies()

    movie_id_1 = dao.create_movie({"title": "The Truman Show", "year": 2000})
    print(f"Movie inserted with ID: {movie_id_1}")
    movie_id_2 = dao.create_movie({"title": "Mad Max", "year": 1979})
    print(f"Movie inserted with ID: {movie_id_2}")
    movie_id_3 = dao.create_movie({"title": "A Bittersweet Life", "year": 2005})
    print(f"Movie inserted with ID: {movie_id_3}")

    movie = dao.get_movie(str(movie_id_1))
    print(f"Movie fetched: {movie}")

    dao.update_movie(str(movie_id_1), {"year": 1998})
    print("Movie updated - changed year")
    movie = dao.get_movie(str(movie_id_1))
    print(f"Updated Movie fetched: {movie}")

    print("All movies:", dao.list_movies())

    dao.delete_movie(str(movie_id_3))
    print("Movie deleted.")
    
    print("UPDATED list - All movies:", dao.list_movies())
    

if __name__ == "__main__":
    main()