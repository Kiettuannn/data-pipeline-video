import uuid

from fastapi import APIRouter, status

from backend.app.core.config import GatewaySettings
from backend.app.core.constants import DAG_CRAWL_VIDEOS
from backend.app.schemas.etl_pipeline import CrawlRunRequest, TriggerRunResponse
from backend.app.services.airflow_client import AirflowClient

router = APIRouter(prefix="/api/v1/etl", tags=["etl-pipeline"])


@router.post("/crawl/runs", response_model=TriggerRunResponse, status_code=status.HTTP_202_ACCEPTED)
async def trigger_crawl_run(body: CrawlRunRequest) -> TriggerRunResponse:
    settings = GatewaySettings()
    client = AirflowClient(settings)
    dag_run_id = f"crawl-{body.batch_date.isoformat()}-{uuid.uuid4().hex[:8]}"
    payload = {
        "dag_run_id": dag_run_id,
        "conf": {
            "batch_date": body.batch_date.isoformat(),
            "source_type": body.source_type.value,
            "targets": body.targets.model_dump(),
            "max_items": body.max_items,
        },
    }
    dag_run = await client.trigger_dag_run(DAG_CRAWL_VIDEOS, payload)
    return TriggerRunResponse(dag_run_id=dag_run["dag_run_id"], dag_state=dag_run["state"])