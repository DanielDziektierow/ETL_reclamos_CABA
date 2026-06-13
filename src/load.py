import sqlite3

def load_to_sql(df, db_path, table_name):

    try:
        conn = sqlite3.connect(db_path)

        df.to_sql(
            table_name,
            conn,
            if_exists="replace",
            index=False
        )

        conn.close()

    except Exception as e:
        raise Exception(f"Error cargando en SQLite: {str(e)}")