# Small project: Testing NoSQL

## Run docker image
docker compose up

## Activate environment (Windows)
Use another terminal, since the previous one is running docker:

.\venv\Scripts\activate

## Mind the path to execute main.py
Don't forget to move into the app folder before executing main.py:
    cd app
    python main.py

OR directly type the whole path:
    python app/main.py

## Note about db surcharge
I added this line to clear the movie list everytime at the start of running main. Easier to read, no data overstacking.
    dao.delete_all_movies() => basically a 'drop table'
