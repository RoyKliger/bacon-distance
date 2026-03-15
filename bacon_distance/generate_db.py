import json
import pandas as pd
import random


DB_PATH = "db.json"
SAMPLE_DB_PATH = "sample_db.json"

titles_df = pd.read_csv(
    "../tsv/title.basics.tsv", sep="\t", usecols=["tconst", "primaryTitle", "titleType"]
)
titles_df = titles_df[titles_df["titleType"] == "movie"]
titles = {row.tconst: row.primaryTitle for row in titles_df.itertuples(index=False)}
print(f"Total movies: {len(titles)}")
# titles = dict(random.sample(list(titles.items()), len(titles) // 10))

principals_df = pd.read_csv(
    "../tsv/title.principals.tsv", sep="\t", usecols=["tconst", "nconst", "category"]
)
principals_df = principals_df[principals_df["category"].isin(["actor", "actress"])]
principals = [
    (row.tconst, row.nconst)
    for row in principals_df.itertuples(index=False)
    if row.tconst in titles
]
nconsts = set(nconst for _, nconst in principals)
print(f"Total actors/actresses for all movies: {len(nconsts)}")

names_df = pd.read_csv(
    "../tsv/name.basics.tsv", sep="\t", usecols=["nconst", "primaryName"]
)
names = {
    row.nconst: row.primaryName
    for row in names_df.itertuples(index=False)
    if row.nconst in nconsts
}
print(f"Total unique actors/actresses: {len(names)}")


def generate_db(max_movies=None, max_actors=None):

    movies = {title: [] for title in titles.values()}
    actors = {}
    for tconst, nconst in principals:
        title = titles.get(tconst)
        name = names.get(nconst)
        if title and name:
            movies[title].append(name)
            if name not in actors:
                actors[name] = []
            actors[name].append(title)

    if max_movies:
        movies = dict(list(movies.items())[:max_movies])
    if max_actors:
        actors = dict(list(actors.items())[:max_actors])

    return {"movies": movies, "actors": actors}


db = generate_db()
with open(DB_PATH, "w") as f:
    json.dump(db, f)


sample_db = generate_db(max_movies=3, max_actors=10)
with open(SAMPLE_DB_PATH, "w") as f:
    json.dump(sample_db, f)
