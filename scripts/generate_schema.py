from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data" / "raw"
SQL_DIR = ROOT / "sql"

SQL_DIR.mkdir(parents=True, exist_ok=True)

tables = {
    "collisions": "dft-road-casualty-statistics-collision-last-5-years.csv",
    "vehicles": "dft-road-casualty-statistics-vehicle-last-5-years.csv",
    "casualties": "dft-road-casualty-statistics-casualty-last-5-years.csv",
}

statements = ["CREATE SCHEMA IF NOT EXISTS staging;"]

for table, filename in tables.items():
    columns = pd.read_csv(DATA_DIR / filename, nrows=0).columns

    definitions = ",\n".join(
        f'    "{col.replace(chr(34), chr(34) * 2)}" TEXT'
        for col in columns
    )

    sql = f"""CREATE TABLE staging.{table} (
{definitions}
);"""

    statements.append(sql)

output = SQL_DIR / "01_create_staging_schema.sql"

output.write_text(
    "\n\n".join(statements) + "\n",
    encoding="utf-8"
)