from control_plane.ingestion_control.domain.models.connector import MssqlConnectorCreate


def test_mssql_connection(payload: MssqlConnectorCreate) -> None:
    try:
        import pyodbc as mssql_python
    except ImportError as err:
        raise RuntimeError("pyodbc package is not installed.") from err

    conn_str = (
        f"SERVER={payload.host},{payload.port};"
        f"DATABASE={payload.database};"
        f"UID={payload.username};"
        f"PWD={payload.password.get_secret_value()};"
        "Encrypt=yes;"
        f"TrustServerCertificate={'yes' if payload.trust_server_certificate else 'no'};"
    )
    with mssql_python.connect(conn_str) as conn, conn.cursor() as cur:
        cur.execute("SELECT 1")
        cur.fetchone()
