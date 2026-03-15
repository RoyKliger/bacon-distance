from flask import Flask, request, jsonify
from bacon_distance.bacon_distance import calculate_bacon_distance
import json

app = Flask(__name__)

DB_PATH = "db.json"

with open(DB_PATH, "r") as f:
    db = json.load(f)

movies = db["movies"]
actors = db["actors"]

@app.route("/bacon_distance", methods=["POST"])
def bacon_distance():
    data = request.get_json()
    actor = data.get("actor")

    distance = calculate_bacon_distance(movies, actors,actor, "Kevin Bacon")
    if distance == -1:
        return jsonify({"error": f"{actor} is not in the database"})
    elif distance == -2:
        return jsonify({"distance": "infinity"})
    else:
        return jsonify({"distance": distance})
