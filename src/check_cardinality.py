import pandas as pd
from pathlib import Path


raw_dir = Path(__file__).resolve().parents[1] / "data" / "raw"

collisions = pd.read_csv(raw_dir / "dft-road-casualty-statistics-collision-last-5-years.csv", dtype={"collision_index": "str"})
vehicles = pd.read_csv(raw_dir / "dft-road-casualty-statistics-vehicle-last-5-years.csv", dtype={"collision_index": "str"})
casualties = pd.read_csv(raw_dir / "dft-road-casualty-statistics-casualty-last-5-years.csv", dtype={"collision_index": "str"})

# Kiểm tra
## Kiểm tra trùng khóa chính
print("Kiểm tra trùng bản ghi")
print("Collisions:")
print(collisions.duplicated(["collision_index"]).sum())

print("Vehicles:")
print(vehicles.duplicated(
    ["collision_index", "vehicle_reference"]
).sum())

print("Casualties:")
print(casualties.duplicated(
    ["collision_index", "casualty_reference"]
).sum())
# Kiểm tra giá trị null
print("Kiểm tra giá trị null")
print(collisions[["collision_index"]].isna().sum())

print(vehicles[[
    "collision_index", "vehicle_reference"
]].isna().sum())

print(casualties[[
    "collision_index", "casualty_reference"
]].isna().sum())


# Collisions - Vehicles
## 1. Một bản ghi tai nạn có bao nhiêu phương tiên ?
print("Collision -> Vehicles")

vehicle_counts = vehicles.groupby(
    "collision_index"
).size()
vehicle_counts = vehicle_counts.reindex(
    collisions["collision_index"],
    fill_value=0
)

print("Min:", vehicle_counts.min())
print("Max:", vehicle_counts.max())
print("Zero:", (vehicle_counts == 0).sum())

## 2. Một bản ghi phương tiện nằm trong bao nhiêu vụ tai nạn ?
print("Vehicles -> Collisions")

matched = vehicles['collision_index'].isin(
    collisions['collision_index']
)
collision_counts = matched.astype(int)

print("Min:", collision_counts.min())
print("Max:", collision_counts.max())
print("Zero:", (~matched).sum())

# Collisions - Casualties
## 3. Một vụ tai nạn có bao nhiêu nạn nhân ?
print("Collisions -> Casualties")

casualty_counts = casualties.groupby(
    "collision_index"
).size()
casualty_counts = casualty_counts.reindex(
    collisions["collision_index"],
    fill_value=0
)

print("Min:", casualty_counts.min())
print("Max:", casualty_counts.max())
print("Zero:", (casualty_counts == 0).sum())

## 4. Một bản ghi nạn nhân nằm trong bao nhiêu vụ tai nạn ?
print("Casualties -> Collisions")

matched = casualties["collision_index"].isin(
    collisions["collision_index"]
)
casualty_counts = matched.astype(int)

print("Min:", matched.astype(int).min())
print("Max:", matched.astype(int).max())
print("Zero:", (~matched).sum())


# Vehicles - Casualties
## 5. Một phương tiện liên quan đến bao nhiêu nạn nhân ?
print("Vehicles -> Casualties")

keys = ["collision_index", "vehicle_reference"]
casualty_counts = casualties.groupby(keys).size()
vehicle_index = pd.MultiIndex.from_frame(vehicles[keys])
casualty_counts = casualty_counts.reindex(
    vehicle_index,
    fill_value=0
)

print("Min:", casualty_counts.min())
print("Max:", casualty_counts.max())
print("Zero:", (casualty_counts == 0).sum())

## 6. Một bản ghi nạn nhân dính đến bao nhiêu phương tiện ?
print("Casulties -> Vehicles")

keys = ["collision_index", "vehicle_reference"]
result = casualties.merge(
    vehicles[keys],
    on=keys,
    how="left",
    indicator=True,
    validate="many_to_one"
)
matched = result["_merge"] == "both"

print("Min:", matched.astype(int).min())
print("Max:", matched.astype(int).max())
print("Zero:", (~matched).sum())