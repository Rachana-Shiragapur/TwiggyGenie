
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

def load_data():
    restaurants = pd.read_csv(DATA_DIR / "restaurants.csv")
    dishes = pd.read_csv(DATA_DIR / "dishes.csv")

    restaurants["is_open"] = (
        restaurants["is_open"].astype(str).str.lower()
        .isin(["true", "1", "yes"])
    )

    dishes["jain_friendly"] = (
        dishes["jain_friendly"].astype(str).str.lower()
        .isin(["true", "1", "yes"])
    )

    return restaurants, dishes


def parse_allergens(value):
    if pd.isna(value) or not str(value).strip():
        return None
    return {x.strip().lower() for x in str(value).split(";")}


def search_dishes(city, diet="veg", allergens=None,
                  budget=None, limit=10):

    restaurants, dishes = load_data()

    # Only consider open restaurants in the selected city
    restaurants = restaurants[
        (restaurants["city"].str.lower() == city.lower()) &
        (restaurants["is_open"])
    ]

    results = dishes.merge(
        restaurants[["id", "name", "city"]],
        left_on="restaurant_id",
        right_on="id",
        suffixes=("", "_restaurant")
    )

    # Diet filter
    if diet == "veg":
        results = results[results["veg_type"] == "veg"]
    elif diet == "jain":
        results = results[results["jain_friendly"]]
    elif diet == "eggetarian":
        results = results[results["veg_type"].isin(["veg", "egg"])]

    # Allergen filter: exclude unknown allergen information
    if allergens:
        blocked = {a.lower() for a in allergens}
        results = results[
            results["allergens"].apply(
                lambda x: (
                    parse_allergens(x) is not None and
                    parse_allergens(x).isdisjoint(blocked)
                )
            )
        ]

    # Budget filter
    if budget is not None:
        results = results[results["price"] <= budget]

    return results.sort_values(
        "rating", ascending=False
    ).head(limit)


if __name__ == "__main__":
    dishes = search_dishes(
        city="Bengaluru",
        diet="veg",
        allergens=["peanut"],
        budget=300
    )

    print("\n--- TWIGGY GENIE FOOD RESULTS ---")
    print(dishes[
        ["id", "name", "name_restaurant", "price", "rating"]
    ].to_string(index=False))

    print("\nTotal matching dishes:", len(dishes))
