from pathlib import Path
import pandas as pd


def load_data(raw_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Đọc 3 bảng dữ liệu thô từ thư mục raw_dir."""
    dtype_map = {"collision_index": "str"}

    collisions = pd.read_csv(
        raw_dir / "dft-road-casualty-statistics-collision-last-5-years.csv",
        dtype=dtype_map,
    )
    vehicles = pd.read_csv(
        raw_dir / "dft-road-casualty-statistics-vehicle-last-5-years.csv",
        dtype=dtype_map,
    )
    casualties = pd.read_csv(
        raw_dir / "dft-road-casualty-statistics-casualty-last-5-years.csv",
        dtype=dtype_map,
    )
    return collisions, vehicles, casualties


def check_primary_keys(
    collisions: pd.DataFrame,
    vehicles: pd.DataFrame,
    casualties: pd.DataFrame,
) -> None:
    """Kiểm tra trùng khóa chính và giá trị null."""
    tables = {
        "Collisions": (collisions, ["collision_index"]),
        "Vehicles": (vehicles, ["collision_index", "vehicle_reference"]),
        "Casualties": (casualties, ["collision_index", "casualty_reference"]),
    }

    print("Kiểm tra trùng bản ghi")
    for name, (df, keys) in tables.items():
        print(f"{name}: {df.duplicated(keys).sum()}")

    print("\nKiểm tra giá trị null")
    for name, (df, keys) in tables.items():
        print(f"{name}:")
        print(df[keys].isna().sum())


def check_relationships(
    collisions: pd.DataFrame,
    vehicles: pd.DataFrame,
    casualties: pd.DataFrame,
) -> None:
    """Kiểm tra quan hệ khóa ngoại (cardinality và orphan records) giữa 3 bảng."""
    keys = ["collision_index", "vehicle_reference"]

    # 1. Collisions -> Vehicles
    print("Collision -> Vehicles")
    vehicle_counts = (
        vehicles.groupby("collision_index")
        .size()
        .reindex(collisions["collision_index"], fill_value=0)
    )
    print("Min:", vehicle_counts.min())
    print("Max:", vehicle_counts.max())
    print("Zero:", (vehicle_counts == 0).sum())

    # 2. Vehicles -> Collisions
    print("\nVehicles -> Collisions")
    matched = vehicles["collision_index"].isin(collisions["collision_index"])
    collision_counts = matched.astype(int)
    print("Min:", collision_counts.min())
    print("Max:", collision_counts.max())
    print("Zero:", (~matched).sum())

    # 3. Collisions -> Casualties
    print("\nCollisions -> Casualties")
    casualty_counts = (
        casualties.groupby("collision_index")
        .size()
        .reindex(collisions["collision_index"], fill_value=0)
    )
    print("Min:", casualty_counts.min())
    print("Max:", casualty_counts.max())
    print("Zero:", (casualty_counts == 0).sum())

    # 4. Casualties -> Collisions
    print("\nCasualties -> Collisions")
    matched = casualties["collision_index"].isin(collisions["collision_index"])
    casualty_counts = matched.astype(int)
    print("Min:", casualty_counts.min())
    print("Max:", casualty_counts.max())
    print("Zero:", (~matched).sum())

    # 5. Vehicles -> Casualties
    print("\nVehicles -> Casualties")
    vehicle_index = pd.MultiIndex.from_frame(vehicles[keys])
    casualty_counts = (
        casualties.groupby(keys)
        .size()
        .reindex(vehicle_index, fill_value=0)
    )
    print("Min:", casualty_counts.min())
    print("Max:", casualty_counts.max())
    print("Zero:", (casualty_counts == 0).sum())

    # 6. Casualties -> Vehicles
    print("\nCasualties -> Vehicles")
    result = casualties.merge(
        vehicles[keys],
        on=keys,
        how="left",
        indicator=True,
        validate="many_to_one",
    )
    matched = result["_merge"] == "both"
    matched_counts = matched.astype(int)
    print("Min:", matched_counts.min())
    print("Max:", matched_counts.max())
    print("Zero:", (~matched).sum())


def main() -> None:
    raw_dir = Path(__file__).resolve().parents[1] / "data" / "raw"
    collisions, vehicles, casualties = load_data(raw_dir)
    check_primary_keys(collisions, vehicles, casualties)
    print("-" * 30)
    check_relationships(collisions, vehicles, casualties)


if __name__ == "__main__":
    main()