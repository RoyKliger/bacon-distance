from flask import Flask, request, jsonify
from flask_cors import CORS
from bacon_distance import calculate_bacon_distance
import json
import os


app = Flask(__name__)
CORS(app)

DB_PATH = os.getenv("DB_PATH", "db.json")

with open(DB_PATH, "r") as f:
    db = json.load(f)

movies = db["movies"]
actors = db["actors"]


@app.route("/bacon_distance", methods=["POST"])
def bacon_distance():
    data = request.get_json()
    actor = data.get("actor")

    distance = calculate_bacon_distance(movies, actors, actor, "Kevin Bacon")
    if distance == -1:
        return jsonify({"error": f"{actor} is not in the database"})
    elif distance == -2:
        return jsonify({"distance": "infinity"})
    else:
        return jsonify({"distance": distance})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
