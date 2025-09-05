import pandas as pd
import sqlite3
import os
import typing

def csv_data_load() -> list:
    current_dir = os.getcwd()

    csv_files = [file for file in os.listdir(current_dir) if file.endswith(".csv")]

    if len(csv_files) == 0:
        print("No csv files found!!")
    else:
        print(f"    ----Found {len(csv_files)} csv files---\n")
        for csv_file in csv_files:
            print(f"    {csv_file}")

    tables = [[] for _ in range(len(csv_files))]

    for i in range(len(csv_files)):
        df = pd.read_csv(csv_files[i])
        for x in range(len(df.columns)):
            tables[i].append(df.columns[x])

    return tables