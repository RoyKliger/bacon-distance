import json
import argparse
from collections import deque
from typing import Dict, List
import os

DB_PATH = os.getenv("DB_PATH", "db.json")


def calculate_bacon_distance(
    movies: Dict[str, List[str]],
    actors: Dict[str, List[str]],
    start_actor: str,
    target_actor: str,
) -> int:
    """Calculate the Bacon distance between two actors."""
    if start_actor not in actors or target_actor not in actors:
        return -1
    visited = {start_actor}
    queue = deque([(start_actor, 0)])

    while queue:
        current_actor, distance = queue.popleft()
        if current_actor == target_actor:
            return distance

        current_actor_movies = actors[current_actor]

        for movie in current_actor_movies:
            for colleague in movies[movie]:
                if colleague not in visited:
                    visited.add(colleague)
                    queue.append((colleague, distance + 1))

    return -2


def main():
    parser = argparse.ArgumentParser("Calculate Bacon distance")
    parser.add_argument("actor", type=str)
    args = parser.parse_args()

    with open(DB_PATH, "r") as f:
        db = json.load(f)

    movies = db["movies"]
    actors = db["actors"]

    distance = calculate_bacon_distance(movies, actors, args.actor, "Kevin Bacon")
    if distance == -1:
        raise Exception(f"{args.actor} is not in the database")
    elif distance == -2:
        print("infinity")
    else:
        print(distance)


if __name__ == "__main__":
    main()
