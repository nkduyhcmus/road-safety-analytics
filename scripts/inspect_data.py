from pathlib import Path

import pandas as pd

raw_dir = Path(__file__).resolve().parents[1] / "data" / "raw"


def main():
    for name in ("collision", "vehicle", "casualty"):
        file = raw_dir / f"dft-road-casualty-statistics-{name}-last-5-years.csv"
        if not file.is_file():
            raise SystemExit(f"Thieu {file.name}. Hay chay download_data.py truoc.")

        print("-" * 13 + name.upper() + "-" * 13)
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
        counts["Percent"] = round((counts["-1"] + counts["NA"]) / len(df), 4) * 100
        print(counts)

        print("\nSo dong trung lap:")
        print(df.duplicated().sum())


if __name__ == "__main__":
    main()
