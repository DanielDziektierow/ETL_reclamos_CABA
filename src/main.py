from extract import extract_csv
from transform import clean_reclamos
from load import load_to_sql
from config import RAW_PATH, DB_PATH, TABLE_NAME
from logger import get_logger

from data_quality import (
    check_not_empty,
    check_required_columns,
    check_null_threshold
)

import sqlite3
import time
import pandas as pd
from sql_views import create_views

start = time.time()
logger = get_logger()


def main():

    try:
        logger.info("Iniciando pipeline")

        # 1. EXTRACT
        logger.info("Extrayendo datos de CSV")
        df = extract_csv(RAW_PATH)

        # 2. LIMPIEZA BÁSICA (CRÍTICO por tu CSV de Excel)
        logger.info("Limpiando datos")
        df = df.dropna(how="all")          # elimina filas completamente vacías
        df = df.dropna(axis=1, how="all")   # elimina columnas completamente vacías
        df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

        # 3. VALIDACIONES BÁSICAS
        logger.info("Validando")
        check_not_empty(df)
        check_required_columns(df, ["Motivo del Reclamo", "Zona"])

        # 4. TRANSFORM
        df = clean_reclamos(df)

        # 5. VALIDACIÓN DE CALIDAD (YA CON DATOS LIMPIOS)
        check_null_threshold(df, threshold=0.95)

        # 6. LOAD
        logger.info("Cargando datos a SQL")
        load_to_sql(df, DB_PATH, TABLE_NAME)

        # 7. VISTAS SQL
        logger.info("Creando vistas SQL")
        conn = sqlite3.connect(DB_PATH)
        create_views(conn)
        conn.close()

        logger.info(f"Pipeline terminado en {time.time() - start:.2f} segundos")
        print("Pipeline terminado correctamente")

    except Exception as e:
        logger.error(f"Error en pipeline: {e}")


if __name__ == "__main__":
    main()