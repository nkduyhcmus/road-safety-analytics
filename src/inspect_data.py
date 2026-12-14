import pandas as pd
from pathlib import Path
from tempfile import NamedTemporaryFile
from time import sleep
import requests

collision_url = "https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-collision-last-5-years.csv"
vehicle_url = "https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-vehicle-last-5-years.csv"
casualty_url = "https://data.dft.gov.uk/road-accidents-safety-data/dft-road-casualty-statistics-casualty-last-5-years.csv"

raw_dir = Path(__file__).resolve().parents[1] / "data" / "raw"
collision_file = raw_dir / "dft-road-casualty-statistics-collision-last-5-years.csv"
vehicle_file = raw_dir / "dft-road-casualty-statistics-vehicle-last-5-years.csv"
casualty_file = raw_dir / "dft-road-casualty-statistics-casualty-last-5-years.csv"


def download_csv(url, file_path):
    mib = 1024 * 1024
    with requests.get(url, stream=True, timeout=(15, 120)) as response:
        response.raise_for_status()
        temp_file = NamedTemporaryFile(dir=file_path.parent, suffix=".part", delete=False)
        temp_path = Path(temp_file.name)
        try:
            downloaded = 0
            next_update = 10 * mib
            with temp_file:
                for chunk in response.iter_content(chunk_size=mib):
                    temp_file.write(chunk)
                    downloaded += len(chunk)
                    if downloaded >= next_update:
                        print(f"  Da tai {downloaded / mib:.0f} MiB", flush=True)
                        next_update += 10 * mib
            temp_path.replace(file_path)
        finally:
            temp_path.unlink(missing_ok=True)

    print(f"  Xong: {downloaded / mib:.1f} MiB", flush=True)


raw_dir.mkdir(parents=True, exist_ok=True)

for url, file_path in (
    (collision_url, collision_file),
    (vehicle_url, vehicle_file),
    (casualty_url, casualty_file),
):
    if file_path.is_file():
        continue

    for attempt in range(1, 4):
        print(f"Dang tai {file_path.name} (lan {attempt}/3)...", flush=True)
        try:
            download_csv(url, file_path)
            break
        except requests.RequestException as error:
            if isinstance(error, requests.HTTPError):
                status = error.response.status_code
                if status < 500 and status not in (408, 429):
                    raise SystemExit(f"Loi tai {file_path.name}: {error}") from error
            if attempt == 3:
                raise SystemExit(f"Loi tai {file_path.name} sau 3 lan: {error}") from error
            print(f"  {error}. Tai lai sau {attempt * 2} giay.", flush=True)
            sleep(attempt * 2)


for name, file in (
    ("COLLISION", collision_file),
    ("VEHICLE", vehicle_file),
    ("CASUALTY", casualty_file)
):
    print("-" * 13 + name + "-" * 13)
    df = pd.read_csv(file, low_memory=False)

    print("Kich thuoc:")
    print(df.shape)

    print("\nTen cac cot:")
    print(df.columns.tolist())

    print("\nThong tin du lieu:")
    df.info()

    print("\n5 dong dau tien:")
    print(df.head())

    print("\nMissing values:")
    counts = pd.DataFrame({
        "-1": (df.eq(-1) | df.eq("-1")).sum(),
        "NA": df.isna().sum()
    })
    counts["Percent"] = round((counts["-1"] + counts["NA"])/len(df), 4) * 100
    print(counts)

    print("\nSo dong trung lap:")
    print(df.duplicated().sum())
