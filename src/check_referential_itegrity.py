import pandas as pd
from pathlib import Path



def main():

    raw_dir = Path(__file__).resolve().parents[1] / "data" / "raw"
    
    file = raw_dir / "dft-road-casualty-statistics-collision-last-5-years.csv"
    collision_df = pd.read_csv(file, low_memory=False)

    file = raw_dir / "dft-road-casualty-statistics-vehicle-last-5-years.csv"
    vehicle_df = pd.read_csv(file, low_memory=False)

    file = raw_dir / "dft-road-casualty-statistics-casualty-last-5-years.csv"
    casualty_df = pd.read_csv(file, low_memory=False)

    print("VEHICLE")
    invalid_vehicles = vehicle_df[
        ~vehicle_df["collision_index"].isin(
            collision_df["collision_index"]
            )
    ]
    print(f"Số giá trị vi phạm Reference Intergrity: {len(invalid_vehicles)}")

    print("CASUALTY")

    keys = ["collision_index", "vehicle_reference"]

    result = casualty_df.merge(
        vehicle_df[keys].drop_duplicates(),
        on=keys,
        how="left",
        indicator=True
    )

    invalid_casualties = result[
        result["_merge"] == "left only"
    ]

    print(f"Số giá trị vi phạm Reference Intergrity: {len(invalid_casualties)}")
    

if __name__ == "__main__":
    main()