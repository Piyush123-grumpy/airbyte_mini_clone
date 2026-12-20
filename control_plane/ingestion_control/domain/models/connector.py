from pydantic import BaseModel, ConfigDict, Field, SecretStr


class MssqlConnectorCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    name: str = Field(min_length=1, max_length=100)
    host: str = Field(min_length=1)
    port: int = Field(default=1433, ge=1, le=65535)
    database: str = Field(min_length=1)
    username: str = Field(min_length=1)
    password: SecretStr
    trust_server_certificate: bool = True


class ConnectorSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    connector_id: str
    name: str
    host: str
    port: int
    database: str
    username: str
    status: str
