# ---
# jupyter:
#   jupytext:
#     text_representation:
#       extension: .py
#       format_name: percent
#       format_version: '1.3'
#       jupytext_version: 1.19.1
#   kernelspec:
#     display_name: Python 3 (ipykernel)
#     language: python
#     name: python3
# ---

# %%
import pandas as pd
import sqlite3

DB_NAME = "hospital.db"

# Read cleaned CSV
df = pd.read_csv("C:/Users/gadde/Downloads/Downloads/appointments_cleaned.csv")

# Connect SQLite database
conn = sqlite3.connect(DB_NAME)

# Insert data into appointments table
df.to_sql(
    "appointments",
    conn,
    if_exists="replace",
    index=False
)

conn.close()

print("CSV data imported successfully!")

# %%
