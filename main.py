"""This file implements the API."""

from os import environ as ENV
from sqlite3 import connect, Connection

from dotenv import load_dotenv
from flask import Flask, g, request

api = Flask(__name__)

## DB handling

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = connect("scores.sqlite")
    return db

@api.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()


## Routes

@api.get("/scores/level-1")
def get_scores():
    """Returns a list of scores for level 1."""
    
    cur = get_db().cursor()
    cur.execute("SELECT * FROM score WHERE level_id = 1;")
    data = cur.fetchall()
    cur.close()
    
    return data


@api.get("/top-scorer")
def get_top_scorer():
    """Returns the top scorer."""

    cur = get_db().cursor()
    cur.execute("SELECT user_name, score FROM score LEFT JOIN user USING (user_id) ORDER BY score DESC LIMIT 1;")
    data = cur.fetchone()
    cur.close()
    
    return data


@api.post("/add-score")
def add_score():
    """Adds a new score."""

    data = request.json

    cur = get_db().cursor()
    cur.execute("INSERT INTO score (user_id, level_id, score) VALUES (?, ?, ?) RETURNING *;", [data["u"], data["l"], data["s"]])
    data = cur.fetchone()
    get_db().commit()
    cur.close()
    print(data)
    return list(data)


if __name__ == "__main__":

    load_dotenv()

    api.run(
        port=ENV["API_PORT"],
        host="0.0.0.0",
        debug=True
    )