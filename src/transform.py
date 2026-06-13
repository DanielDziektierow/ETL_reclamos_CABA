def clean_reclamos(df):

    if df is None or df.empty:
        raise Exception("DataFrame vacío en transformación")

    df = df.dropna(how="all")
    df = df.dropna(axis=1, how="all")

    # eliminar columnas Unnamed
    df = df.loc[:, ~df.columns.str.contains("^Unnamed")]

    if "Motivo del Reclamo" in df.columns:
        df["Motivo del Reclamo"] = (
            df["Motivo del Reclamo"]
            .str.upper()
            .str.strip()
            .str.replace(".", "", regex=False)
        )

    return df