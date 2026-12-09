#!/usr/bin/env python3
"""Builds the static Doomsday MCU addon (Stremio format, works in Nuvio).

Run:  python3 build.py
Output goes to ./docs, ready for GitHub Pages (Settings -> Pages -> main /docs).
A GitHub Action re-runs this daily so the Doomsday countdown stays current.
"""
import json
import os
import shutil
from datetime import date

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs")
DOOMSDAY = date(2026, 12, 18)
POSTER = "https://images.metahub.space/poster/medium/{}/img"
BACKGROUND = "https://images.metahub.space/background/medium/{}/img"

# (title, imdb id, type, release date, phase) -- in release order.
# IDs checked against Cinemeta (the metadata Nuvio/Stremio use).
TITLES = [
    ("Iron Man", "tt0371746", "movie", "2008-05-02", 1),
    ("The Incredible Hulk", "tt0800080", "movie", "2008-06-13", 1),
    ("Iron Man 2", "tt1228705", "movie", "2010-05-07", 1),
    ("Thor", "tt0800369", "movie", "2011-05-06", 1),
    ("Captain America: The First Avenger", "tt0458339", "movie", "2011-07-22", 1),
    ("The Avengers", "tt0848228", "movie", "2012-05-04", 1),
    ("Iron Man 3", "tt1300854", "movie", "2013-05-03", 2),
    ("Thor: The Dark World", "tt1981115", "movie", "2013-11-08", 2),
    ("Captain America: The Winter Soldier", "tt1843866", "movie", "2014-04-04", 2),
    ("Guardians of the Galaxy", "tt2015381", "movie", "2014-08-01", 2),
    ("Avengers: Age of Ultron", "tt2395427", "movie", "2015-05-01", 2),
    ("Ant-Man", "tt0478970", "movie", "2015-07-17", 2),
    ("Captain America: Civil War", "tt3498820", "movie", "2016-05-06", 3),
    ("Doctor Strange", "tt1211837", "movie", "2016-11-04", 3),
    ("Guardians of the Galaxy Vol. 2", "tt3896198", "movie", "2017-05-05", 3),
    ("Spider-Man: Homecoming", "tt2250912", "movie", "2017-07-07", 3),
    ("Thor: Ragnarok", "tt3501632", "movie", "2017-11-03", 3),
    ("Black Panther", "tt1825683", "movie", "2018-02-16", 3),
    ("Avengers: Infinity War", "tt4154756", "movie", "2018-04-27", 3),
    ("Ant-Man and the Wasp", "tt5095030", "movie", "2018-07-06", 3),
    ("Captain Marvel", "tt4154664", "movie", "2019-03-08", 3),
    ("Avengers: Endgame", "tt4154796", "movie", "2019-04-26", 3),
    ("Spider-Man: Far From Home", "tt6320628", "movie", "2019-07-02", 3),
    ("WandaVision", "tt9140560", "series", "2021-01-15", 4),
    ("The Falcon and the Winter Soldier", "tt9208876", "series", "2021-03-19", 4),
    ("Loki", "tt9140554", "series", "2021-06-09", 4),
    ("Black Widow", "tt3480822", "movie", "2021-07-09", 4),
    ("What If...?", "tt10168312", "series", "2021-08-11", 4),
    ("Shang-Chi and the Legend of the Ten Rings", "tt9376612", "movie", "2021-09-03", 4),
    ("Eternals", "tt9032400", "movie", "2021-11-05", 4),
    ("Hawkeye", "tt10160804", "series", "2021-11-24", 4),
    ("Spider-Man: No Way Home", "tt10872600", "movie", "2021-12-17", 4),
    ("Moon Knight", "tt10234724", "series", "2022-03-30", 4),
    ("Doctor Strange in the Multiverse of Madness", "tt9419884", "movie", "2022-05-06", 4),
    ("Ms. Marvel", "tt10857164", "series", "2022-06-08", 4),
    ("Thor: Love and Thunder", "tt10648342", "movie", "2022-07-08", 4),
    ("She-Hulk: Attorney at Law", "tt10857160", "series", "2022-08-18", 4),
    ("Werewolf by Night", "tt15318872", "movie", "2022-10-07", 4),
    ("Black Panther: Wakanda Forever", "tt9114286", "movie", "2022-11-11", 4),
    ("The Guardians of the Galaxy Holiday Special", "tt13623136", "movie", "2022-11-25", 4),
    ("Ant-Man and the Wasp: Quantumania", "tt10954600", "movie", "2023-02-17", 5),
    ("Guardians of the Galaxy Vol. 3", "tt6791350", "movie", "2023-05-05", 5),
    ("Secret Invasion", "tt13157618", "series", "2023-06-21", 5),
    ("The Marvels", "tt10676048", "movie", "2023-11-10", 5),
    ("Echo", "tt13966962", "series", "2024-01-09", 5),
    ("Deadpool & Wolverine", "tt6263850", "movie", "2024-07-26", 5),
    ("Agatha All Along", "tt15571732", "series", "2024-09-18", 5),
    ("Your Friendly Neighborhood Spider-Man", "tt16027074", "series", "2025-01-29", 5),
    ("Captain America: Brave New World", "tt14513804", "movie", "2025-02-14", 5),
    ("Daredevil: Born Again", "tt18923754", "series", "2025-03-04", 5),
    ("Thunderbolts*", "tt20969586", "movie", "2025-05-02", 5),
    ("Ironheart", "tt13623126", "series", "2025-06-24", 5),
    ("The Fantastic Four: First Steps", "tt10676052", "movie", "2025-07-25", 6),
    ("Eyes of Wakanda", "tt13968252", "series", "2025-08-01", 6),
    ("Marvel Zombies", "tt16027014", "series", "2025-09-24", 6),
    ("Wonder Man", "tt21066182", "series", "2026-01-27", 6),
    ("The Punisher: One Last Kill", "tt36042156", "movie", "2026-05-12", 6),
    ("Spider-Man: Brand New Day", "tt22084616", "movie", "2026-07-31", 6),
    ("VisionQuest", "tt23112594", "series", "2026-10-14", 6),
    ("Avengers: Doomsday", "tt21357150", "movie", "2026-12-18", 6),
]
BY_ID = {t[1]: t for t in TITLES}

# Movies in story order (approximate in-universe timeline).
TIMELINE = [
    "tt0458339", "tt4154664", "tt0371746", "tt1228705", "tt0800080", "tt0800369",
    "tt0848228", "tt1981115", "tt1300854", "tt1843866", "tt2015381", "tt3896198",
    "tt2395427", "tt0478970", "tt3498820", "tt3480822", "tt1825683", "tt2250912",
    "tt1211837", "tt3501632", "tt5095030", "tt4154756", "tt4154796", "tt9376612",
    "tt6320628", "tt9032400", "tt10872600", "tt9419884", "tt10648342", "tt9114286",
    "tt10954600", "tt6791350", "tt10676048", "tt6263850", "tt14513804", "tt20969586",
    "tt10676052", "tt22084616", "tt21357150",
]

# Essentials going into Doomsday, in release order.
ROAD = [
    "tt4154756", "tt4154796", "tt9140554", "tt10872600", "tt9419884", "tt9114286",
    "tt10954600", "tt6263850", "tt14513804", "tt20969586", "tt10676052",
    "tt22084616", "tt21357150",
]

PHASES = [f"Phase {n}" for n in range(1, 7)] + ["Infinity Saga", "Multiverse Saga"]


def countdown(today):
    days = (DOOMSDAY - today).days
    if days > 1:
        return f"Avengers: Doomsday hits theaters in {days} days (Dec 18, 2026)."
    if days == 1:
        return "Avengers: Doomsday hits theaters tomorrow!"
    if days == 0:
        return "Avengers: Doomsday is in theaters TODAY!"
    return "Avengers: Doomsday is out now in theaters."


def preview(imdb, today, number=None):
    name, _, typ, released, phase = BY_ID[imdb]
    word = "released" if date.fromisoformat(released) <= today else "coming"
    desc = f"Phase {phase} · {word} {released}"
    if number is not None:
        desc = f"#{number} · " + desc
    if imdb == "tt21357150":
        desc = countdown(today) + " " + desc
    return {
        "id": imdb,
        "type": typ,
        "name": name,
        "poster": POSTER.format(imdb),
        "background": BACKGROUND.format(imdb),
        "releaseInfo": released[:4],
        "description": desc,
    }


def write(path, data):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, separators=(",", ":"))


def catalog(ids, today):
    return {"metas": [preview(i, today, n) for n, i in enumerate(ids, 1)]}


def in_group(t, group):
    phase = t[4]
    if group == "Infinity Saga":
        return phase <= 3
    if group == "Multiverse Saga":
        return phase >= 4
    return group == f"Phase {phase}"


def build(today=None):
    today = today or date.today()
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)

    release_all = [t[1] for t in TITLES]
    release_movies = [t[1] for t in TITLES if t[2] == "movie"]
    release_series = [t[1] for t in TITLES if t[2] == "series"]

    catalogs = [
        ("movie", "mcu-saga-release", "MCU · Full Saga (Release Order)", release_all, True),
        ("movie", "mcu-road-to-doomsday", "MCU · Road to Doomsday", ROAD, False),
        ("movie", "mcu-movies-release", "MCU · Movies (Release Order)", release_movies, True),
        ("movie", "mcu-movies-timeline", "MCU · Movies (Timeline Order)", TIMELINE, False),
        ("series", "mcu-series-release", "MCU · Series (Release Order)", release_series, True),
    ]

    manifest = {
        "id": "community.doomsday.mcu",
        "version": "1.0.0",
        "name": "Doomsday · MCU Watch Orders",
        "description": "Walk the MCU in release order, timeline order, by phase, or the "
                       "essentials on the road to Avengers: Doomsday. " + countdown(today),
        "logo": POSTER.format("tt21357150"),
        "background": BACKGROUND.format("tt21357150"),
        "resources": ["catalog"],
        "types": ["movie", "series"],
        "idPrefixes": ["tt"],
        "catalogs": [],
        "behaviorHints": {"configurable": False, "configurationRequired": False},
    }

    for typ, cid, name, ids, phased in catalogs:
        entry = {"type": typ, "id": cid, "name": name}
        if phased:
            entry["extra"] = [{"name": "genre", "options": PHASES, "isRequired": False}]
            entry["genres"] = PHASES
            for group in PHASES:
                sub = [i for i in ids if in_group(BY_ID[i], group)]
                write(f"catalog/{typ}/{cid}/genre={group}.json", catalog(sub, today))
        manifest["catalogs"].append(entry)
        write(f"catalog/{typ}/{cid}.json", catalog(ids, today))

    write("manifest.json", manifest)
    # Lets GitHub Pages serve files as-is.
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    print(f"Built {len(manifest['catalogs'])} catalogs into {OUT} ({countdown(today)})")


if __name__ == "__main__":
    assert all(i in BY_ID for i in TIMELINE + ROAD)
    build()
