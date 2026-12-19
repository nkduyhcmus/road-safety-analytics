from pathlib import Path
from tempfile import NamedTemporaryFile
from time import sleep

import requests

base_url = "https://data.dft.gov.uk/road-accidents-safety-data"
raw_dir = Path(__file__).resolve().parents[1] / "data" / "raw"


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


def main():
    raw_dir.mkdir(parents=True, exist_ok=True)

    for name in ("collision", "vehicle", "casualty"):
        file_path = raw_dir / f"dft-road-casualty-statistics-{name}-last-5-years.csv"
        url = f"{base_url}/{file_path.name}"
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


if __name__ == "__main__":
    main()
