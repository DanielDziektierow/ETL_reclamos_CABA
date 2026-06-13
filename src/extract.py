import pandas as pd

def extract_csv(path):

    try:
        df = pd.read_csv(
            path,
            sep=";",
            encoding="latin1",
            low_memory=False
        )

        return df

    except FileNotFoundError:
        raise Exception(f"No se encontró el archivo: {path}")

    except Exception as e:
        raise Exception(f"Error leyendo CSV: {str(e)}")