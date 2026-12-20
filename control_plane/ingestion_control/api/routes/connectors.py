from uuid import uuid4

from control_plane.ingestion_control.domain.models.connector import (
    ConnectorSummary,
    MssqlConnectorCreate,
)
from control_plane.ingestion_control.domain.services.connector_service import (
    test_mssql_connection,
)
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/connectors", tags=["connectors"])


@router.post("/mssql", response_model=ConnectorSummary, status_code=201)
def create_mssql_connector(payload: MssqlConnectorCreate):
    try:
        test_mssql_connection(payload)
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
