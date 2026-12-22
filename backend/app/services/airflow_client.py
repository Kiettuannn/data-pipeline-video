import httpx

from backend.app.core.config import GatewaySettings
from backend.app.core.constants import HTTP_TIMEOUT_SECONDS


class AirflowClient:
    def __init__(self, settings: GatewaySettings) -> None:
        self._base_url = settings.airflow_base_url.rstrip("/")
        self._auth = (settings.airflow_username, settings.airflow_password)

    async def trigger_dag_run(self, dag_id: str, payload: dict) -> dict:
        url = f"{self._base_url}/api/v1/dags/{dag_id}/dagRuns"
        async with httpx.AsyncClient(auth=self._auth, timeout=HTTP_TIMEOUT_SECONDS) as client:
            response = await client.post(url, json=payload)
            response.raise_for_status()
            return response.json()