import pandas as pd
import os
from neo4j import GraphDatabase
import time


TSV_PATH = os.getenv("TSV_PATH", "../tsv")
URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
USER = os.getenv("NEO4J_USER", "neo4j")
PASSWORD = os.getenv("NEO4J_PASSWORD", "password")


def generate_db():
    """Generates a Neo4j graph database from the imdb .tsv files."""
    driver = GraphDatabase.driver(URI, auth=(USER, PASSWORD))
    driver.verify_connectivity()

    with driver.session() as session:
        session.run("MATCH (n) DETACH DELETE n")

        titles_df = pd.read_csv(
            f"{TSV_PATH}/title.basics.tsv",
            sep="\t",
            usecols=["tconst", "primaryTitle", "titleType"],
        )
        titles_df = titles_df[titles_df["titleType"] == "movie"]
        titles_df = titles_df.dropna(subset=["primaryTitle"])
        titles = titles_df.to_dict(orient="records")

        session.run(
            """
            UNWIND $titles AS title
            CREATE (:Movie {id: title.tconst, name: title.primaryTitle})
            """,
            titles=titles,
        )

        names_df = pd.read_csv(
            f"{TSV_PATH}/name.basics.tsv",
            sep="\t",
            usecols=["nconst", "primaryName"],
        )
        names = names_df.to_dict(orient="records")

        session.run(
            """
            UNWIND $names AS name
            CREATE (:Actor {id: name.nconst, name: name.primaryName})
            """,
            names=names,
        )

        principals_df = pd.read_csv(
            f"{TSV_PATH}/title.principals.tsv",
            sep="\t",
            usecols=["tconst", "nconst", "category"],
        )
        principals_df = principals_df[
            principals_df["category"].isin(["actor", "actress"])
        ]
        principals = principals_df.to_dict(orient="records")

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
    time.sleep(10)
    generate_db()
