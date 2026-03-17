import pandas as pd
import os
from neo4j import GraphDatabase
import time


TSV_PATH = os.getenv("TSV_PATH", "../tsv")
URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
USER = os.getenv("NEO4J_USER", "neo4j")
PASSWORD = os.getenv("NEO4J_PASSWORD", "password")

CHUNK_SIZE = 100000


def generate_db():
    """Generates a Neo4j graph database from the imdb .tsv files."""
    driver = GraphDatabase.driver(URI, auth=(USER, PASSWORD))
    driver.verify_connectivity()
    print("Connected to database successfully.", flush=True)

    with driver.session() as session:
        print("Clearing existing data...", flush=True)
        session.run(
            """
            MATCH (n)
            WITH n LIMIT 10000
            DETACH DELETE n
        """
        )

        print("Creating constraints and indexes...", flush=True)
        session.run(
            "CREATE CONSTRAINT actor_id IF NOT EXISTS FOR (a:Actor) REQUIRE a.id IS UNIQUE"
        )
        session.run(
            "CREATE CONSTRAINT movie_id IF NOT EXISTS FOR (m:Movie) REQUIRE m.id IS UNIQUE"
        )

        session.run(
            "CREATE INDEX actor_name_index IF NOT EXISTS FOR (a:Actor) ON (a.name)"
        )
        session.run(
            "CREATE INDEX movie_title_index IF NOT EXISTS FOR (m:Movie) ON (m.title)"
        )

        print("Loading titles...", flush=True)
        titles_chunks = pd.read_csv(
            f"{TSV_PATH}/title.basics.tsv",
            sep="\t",
            usecols=["tconst", "primaryTitle", "titleType"],
            chunksize=CHUNK_SIZE,
        )
        print("Inserting movies...", flush=True)
        for chunk in titles_chunks:
            titles_chunk = chunk[chunk["titleType"] == "movie"].dropna(
                subset=["tconst", "primaryTitle"]
            )
            titles = titles_chunk.to_dict(orient="records")
            session.run(
                """
                UNWIND $titles AS title
                MERGE (:Movie {id: title.tconst, name: title.primaryTitle})
                """,
                titles=titles,
            )

        print("Loading actors...", flush=True)
        names_chunks = pd.read_csv(
            f"{TSV_PATH}/name.basics.tsv",
            sep="\t",
            usecols=["nconst", "primaryName"],
            chunksize=CHUNK_SIZE,
        )
        print("Inserting actors...", flush=True)
        for chunk in names_chunks:
            names = chunk.dropna(subset=["nconst", "primaryName"]).to_dict(
                orient="records"
            )
            session.run(
                """
                UNWIND $names AS name
                MERGE (:Actor {id: name.nconst, name: name.primaryName})
                """,
                names=names,
            )
        print("Loading principals...", flush=True)
        principals_chunks = pd.read_csv(
            f"{TSV_PATH}/title.principals.tsv",
            sep="\t",
            usecols=["tconst", "nconst", "category"],
            chunksize=CHUNK_SIZE,
        )
        print("Inserting principals...", flush=True)
        for chunk in principals_chunks:
            principals_chunk = (
                chunk[chunk["category"].isin(["actor", "actress"])]
                .dropna(subset=["tconst", "nconst"])
                .drop(columns=["category"])
            )
            principals = principals_chunk.to_dict(orient="records")
            session.run(
                """
                UNWIND $principals AS principal
                MATCH (a:Actor {id: principal.nconst}), (m:Movie {id: principal.tconst})
                CREATE (a)-[:ACTED_IN]->(m)
                """,
                principals=principals,
            )

    driver.close()


if __name__ == "__main__":
    time.sleep(15)
    generate_db()
    print("SUCCESS: Database generation complete.", flush=True)
