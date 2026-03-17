import argparse
import os
from neo4j import GraphDatabase


URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
USER = os.getenv("NEO4J_USER", "neo4j")
PASSWORD = os.getenv("NEO4J_PASSWORD", "password")

driver = GraphDatabase.driver(URI, auth=(USER, PASSWORD))


def calculate_bacon_distance(start_actor: str, target_actor: str) -> int:
    """Calculate the Bacon distance between two actors."""
    start_actor = start_actor.strip()
    target_actor = target_actor.strip()

    with driver.session() as session:
        actors_in_db = session.run(
            """
            MATCH (a:Actor)
            WHERE a.name IN [$start_actor, $target_actor]
            RETURN a.name as name
            """,
            start_actor=start_actor,
            target_actor=target_actor,
        ).values("name")

        actor_names = set([actor[0] for actor in actors_in_db])
        print(actor_names)
        if len(actor_names) < 2:
            if start_actor == target_actor and len(actor_names) == 1:
                return 0
            else:
                return -1

        result = session.run(
            """
            MATCH (start:Actor {name: $start_actor}), (target:Actor {name: $target_actor})
            MATCH p = shortestPath((start)-[:ACTED_IN*]-(target))
            RETURN length(p) / 2 AS distance
            """,
            start_actor=start_actor,
            target_actor=target_actor,
        ).single()

        if result and result["distance"] is not None:
            return int(result["distance"])
        else:
            return -2


def main():
    parser = argparse.ArgumentParser("Calculate Bacon distance")
    parser.add_argument("actor", type=str)
    args = parser.parse_args()

    distance = calculate_bacon_distance(args.actor, "Kevin Bacon")
    if distance == -1:
        raise Exception(f"{args.actor} is not in the database")
    elif distance == -2:
        print("infinity")
    else:
        print(distance)


if __name__ == "__main__":
    main()
