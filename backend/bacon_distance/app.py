from flask import Flask, request, jsonify
from flask_cors import CORS
from bacon_distance import calculate_bacon_distance


app = Flask(__name__)
CORS(app)


@app.route("/bacon_distance", methods=["POST"])
def bacon_distance():
    data = request.get_json()
    actor = data.get("actor")

    distance = calculate_bacon_distance(actor, "Kevin Bacon")
    if distance == -1:
        return jsonify({"error": f"{actor} is not in the database"})
    elif distance == -2:
        return jsonify({"distance": "infinity"})
    else:
        return jsonify({"distance": distance})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
