import pandas as pd
import sqlite3
import os
import typing
from time import sleep

def csv_data_load():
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

    return csv_files,tables

def create_tables_of_db( csv_files:list , tables:list , db_name:str ):
    if not db_name.endswith(".db"):
        db_name+=".db"
    conn= sqlite3.connect(os.path.abspath(f"{db_name}"))
    cursor=conn.cursor()

    type_mapping={
        "1":"INTEGER",
        "2":"BOOLEAN",
        "3":"TEXT",
        "4":"DATETIME"
    }

    for i in range(len(csv_files)):
        table_name= os.path.splitext(csv_files[i])[0]
        columns_def= []

        print("Table adding...")
        sleep(3)
        print("Be patient!!")
        sleep(3)
        print(f"    --- Table {table_name} is added!! ---")
        sleep(1)
        print(f"    --- Attributes adding to table {table_name} ---")
        for column_name in tables[i]:
            while True:
                print(f"Please choose type of attribute: {column_name}")
                print("1. INTEGER\n2. BOOLEAN\n3. TEXT\n4. DATETIME")
                input_type=input("Your choice (1-4): ").strip()
                if input_type in type_mapping:
                    column_type=type_mapping[input_type]
                    is_PK=input(f"Should '{column_name}' be Primary Key? (y/n)")
                    pk_stmt= " PRIMARY KEY" if is_PK == "y" else ""

                    is_NNULL = input(f"Should '{column_name}' be Not Null? (y/n)")
                    nnull_stmt = " NOT NULL" if is_NNULL == "y" else ""

                    columns_def.append(f"{column_name} {column_type}{pk_stmt}{nnull_stmt}")
                    break
                else:
                    print("Invalid choice. Please Enter => (1-4)")
        create_query = f"CREATE TABLE {table_name} ({', '.join(columns_def)});"
        cursor.execute(create_query)
    conn.commit()
    conn.close()
    print("All tables and attributes added on your prefer successfully.")


def main():
    csv_files,tables=csv_data_load()

    db_name=input("Enter name for your SQLite database (without .db): ").strip()
    create_tables_of_db(csv_files, tables, db_name)

if __name__=="__main__":
    main()
