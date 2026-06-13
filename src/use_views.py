import pandas as pd
import sqlite3

conn = sqlite3.connect("reclamos.db")

df = pd.read_sql("SELECT * FROM kpi_zonas", conn)

print(df)