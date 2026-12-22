"""Create an explicitly fictional movie catalog to demo the original algorithm."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent
target = ROOT / "dataset" / "movie_data.csv"
if target.exists():
    raise SystemExit("movie_data.csv already exists. No files changed.")
target.parent.mkdir(parents=True, exist_ok=True)
(ROOT / "model").mkdir(exist_ok=True)

groups = {
    "Action": ("Harbor Signal", "rescue chase waterfront mission undercover"),
    "Thriller": ("Midnight Ledger", "investigation suspense conspiracy hidden code"),
    "Romance": ("Orchard Letters", "friendship affection reunion letters relationship"),
    "Comedy": ("Market Mayhem", "mistaken identity neighborhood humor mishap festival"),
    "Drama": ("Quiet Window", "family healing community personal journey"),
    "Horror": ("Lantern Hollow", "haunting shadows isolated village mystery"),
    "Crime": ("Glass Evidence", "detective evidence theft investigation courtroom"),
    "Mystery": ("Clockmaker's Map", "puzzle secret clues forgotten archive"),
    "Adventure": ("River Compass", "expedition discovery river journey wilderness"),
    "Fantasy": ("Moonlit Archive", "magic enchanted kingdom prophecy ancient"),
}
suffixes = ["Dawn", "Echo", "Crossroads", "Return", "Beyond", "Afterglow"]
columns = ["ID","Movie Name","Year","Timing(min)","Rating(10)","Votes",
           "Genre","Language","Plot","Director","Cast","features"]
with target.open("w", newline="", encoding="utf-8") as handle:
    writer = csv.DictWriter(handle, fieldnames=columns)
    writer.writeheader()
    for group_index, (genre,(name,words)) in enumerate(groups.items()):
        for i,suffix in enumerate(suffixes):
            title = f"DEMO: {name} - {suffix}"
            plot = f"Fictional sample story about {words}."
            writer.writerow({
                "ID":f"demo-{group_index}-{i}", "Movie Name":title,
                "Year":2020+i, "Timing(min)":90+i*5,
                "Rating(10)":round(6.5+i*0.3,1), "Votes":1000+i*500,
                "Genre":genre, "Language":"tamil" if group_index<5 else "english",
                "Plot":plot, "Director":f"Fictional director {group_index+1}",
                "Cast":f"Fictional actor {i+1}",
                "features":f"{genre} {words} {words} {suffix}"
            })
print("Created 60 fictional DEMO entries. Run python train_model.py next.")
