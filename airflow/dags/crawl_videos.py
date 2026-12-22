from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.trigger_dagrun import TriggerDagRunOperator
from airflow.providers.docker.operators.docker import DockerOperator

from bronze_constants import (
    DAG_BRONZE_INGESTION,
    DOCKER_HOST_URL,
    DOCKER_NETWORK_NAME,
    ETL_CRAWLER_IMAGE,
    MINIO_CONTAINER_ENV,
)

DEFAULT_ARGS = {
    "owner": "data-platform",
    "retries": 1,
    "retry_delay": timedelta(minutes=1),
}

LANDING_PREFIX_TEMPLATE = "{{ dag_run.conf.get('source_type', 'tiktok_crawler') }}/{{ dag_run.conf.get('batch_date', ds) }}/{{ dag_run.run_id }}/"

with DAG(
    dag_id="crawl_videos",
    default_args=DEFAULT_ARGS,
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False,
    tags=["crawl", "landing"],
) as dag:
    crawl_task = DockerOperator(
        task_id="crawl_and_upload_landing",
        image=ETL_CRAWLER_IMAGE,
        docker_url=DOCKER_HOST_URL,
        network_mode=DOCKER_NETWORK_NAME,
        auto_remove="success",
        mount_tmp_dir=False,
        environment=MINIO_CONTAINER_ENV,
        command=[
            "python",
            "-m",
            "etl.crawler.run",
            "--landing-prefix",
            LANDING_PREFIX_TEMPLATE,
            "--targets-json",
            "{{ dag_run.conf['targets'] | tojson }}",
        ],
    )

    trigger_bronze = TriggerDagRunOperator(
        task_id="trigger_bronze_ingestion",
        trigger_dag_id=DAG_BRONZE_INGESTION,
        trigger_run_id="bronze-{{ dag_run.run_id }}",
        conf={
            "batch_date": "{{ dag_run.conf.get('batch_date', ds) }}",
            "source_type": "{{ dag_run.conf.get('source_type', 'tiktok_crawler') }}",
            "landing_prefix": LANDING_PREFIX_TEMPLATE,
        },
        reset_dag_run=False,
        wait_for_completion=False,
    )

    crawl_task >> trigger_bronze