from uuid import uuid4

from fastapi import APIRouter, HTTPException

from ingestion_control.domain.models.connector import (
    ConnectorSummary,
    MssqlConnectorCreate,
)

router = APIRouter(prefix="/connectors", tags=["connectors"])


def _test_mssql_connection(payload: MssqlConnectorCreate) -> None:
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


@router.post("/mssql", response_model=ConnectorSummary, status_code=201)
def create_mssql_connector(payload: MssqlConnectorCreate):
    try:
        _test_mssql_connection(payload)
    except Exception as exc:
        raise HTTPException(status_code=400, detail=f"Connection failed: {exc}") from exc

    connector_id = str(uuid4())

    # TODO:
    # 1. Encrypt payload.password.get_secret_value() and store a Kubernetes Secret
    #    (or Vault/KMS record) keyed by connector_id.
    # 2. Save non-secret metadata (host, port, database, username, watermarks)
    #    in your control-plane DB.

    return ConnectorSummary(
        connector_id=connector_id,
        name=payload.name,
        host=payload.host,
        port=payload.port,
        database=payload.database,
        username=payload.username,
        status="verified",
    )
