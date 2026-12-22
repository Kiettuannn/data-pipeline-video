from datetime import datetime, timedelta

from airflow import DAG
from airflow.providers.docker.operators.docker import DockerOperator

from bronze_constants import (
    DOCKER_HOST_URL,
    DOCKER_NETWORK_NAME,
    ETL_BRONZE_IMAGE,
    MINIO_CONTAINER_ENV,
    PIPELINE_CONTAINER_ENV,
)

DEFAULT_ARGS = {
    "owner": "data-platform",
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
}

with DAG(
    dag_id="bronze_ingestion",
    default_args=DEFAULT_ARGS,
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["bronze", "ingestion"],
) as dag:
    DockerOperator(
        task_id="run_bronze_ingestion",
        image=ETL_BRONZE_IMAGE,
        docker_url=DOCKER_HOST_URL,
        network_mode=DOCKER_NETWORK_NAME,
        auto_remove="success",
        mount_tmp_dir=False,
        environment={**MINIO_CONTAINER_ENV, **PIPELINE_CONTAINER_ENV},
        command=(
            "python -m etl.bronze.run "
            "--batch-date {{ dag_run.conf.get('batch_date', ds) }} "
            "--source-type {{ dag_run.conf.get('source_type', 'tiktok_crawler') }} "
            "--landing-prefix {{ dag_run.conf['landing_prefix'] }} "
            "--idempotency-key {{ dag_run.run_id }}"
        ),
    )