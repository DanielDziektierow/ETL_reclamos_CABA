def create_views(conn):

    queries = [

        """
        CREATE VIEW IF NOT EXISTS kpi_motivos AS
        SELECT "Motivo del Reclamo", COUNT(*) AS total
        FROM reclamos
        GROUP BY "Motivo del Reclamo"
        """,

        """
        CREATE VIEW IF NOT EXISTS kpi_zonas AS
        SELECT Zona, COUNT(*) AS total
        FROM reclamos
        GROUP BY Zona
        """
    ]

    for q in queries:
        conn.execute(q)

    conn.commit()