import pika
from neo4j import GraphDatabase
import os
import json
import time


URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
USER = os.getenv("NEO4J_USER", "neo4j")
PASSWORD = os.getenv("NEO4J_PASSWORD", "password")

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")


def add_new_movie(ch, method, properties, body):
    data = json.loads(body)
    movie_name = data["Name"]
    actors = data["Actors"]

    with driver.session() as session:
        session.run(
            """
            MERGE (m:Movie {name: $movie_name})
            WITH m
            UNWIND $actors as actor
            MERGE (a:Actor {name: actor})
            MERGE (a)-[:ACTED_IN]->(m)
            """,
            movie_name=movie_name,
            actors=actors,
        )

    print(f"Added movie {movie_name}", flush=True)

    ch.basic_ack(delivery_tag=method.delivery_tag)


time.sleep(15)

driver = GraphDatabase.driver(URI, auth=(USER, PASSWORD))

connection = pika.BlockingConnection(pika.ConnectionParameters(RABBITMQ_HOST))
channel = connection.channel()
channel.queue_declare(queue="new_movies", durable=True)

channel.basic_consume(queue="new_movies", on_message_callback=add_new_movie)

print("Waiting for new movies...", flush=True)
channel.start_consuming()
