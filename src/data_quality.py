import logging

logger = logging.getLogger(__name__)


def check_not_empty(df):
    if df is None or df.empty:
        raise Exception("❌ DataFrame vacío")
    return True


def check_required_columns(df, required_cols):
    missing = [col for col in required_cols if col not in df.columns]

    if missing:
        raise Exception(f"❌ Faltan columnas: {missing}")

    return True


def check_null_threshold(df, threshold=0.95, mode="warn"):
    """
    Detecta columnas con alta proporción de nulos.

    mode:
        - "warn" → solo log (recomendado)
        - "drop" → elimina columnas problemáticas
        - "raise" → rompe pipeline (estricto)
    """

    bad_cols = []

    for col in df.columns:
        null_ratio = df[col].isna().mean()

        if null_ratio > threshold:
            bad_cols.append((col, round(null_ratio, 2)))

    if bad_cols:

        if mode == "raise":
            raise Exception(f"❌ Columnas con demasiados nulos: {bad_cols}")

        elif mode == "drop":
            cols_to_drop = [c[0] for c in bad_cols]
            logger.warning(f"Eliminando columnas con muchos nulos: {cols_to_drop}")
            df.drop(columns=cols_to_drop, inplace=True)

        else:  # warn (default)
            logger.warning(f"Columnas con muchos nulos (revisar): {bad_cols}")

    return df