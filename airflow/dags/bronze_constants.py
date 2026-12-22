import os

DOCKER_HOST_URL = "unix:///var/run/docker.sock"
DOCKER_NETWORK_NAME = os.environ.get("DOCKER_NETWORK_NAME", "data_pipeline_net")
ETL_CRAWLER_IMAGE = os.environ.get("ETL_CRAWLER_IMAGE", "etl-crawler:latest")
ETL_BRONZE_IMAGE = os.environ.get("ETL_BRONZE_IMAGE", "etl-bronze:latest")
DAG_BRONZE_INGESTION = "bronze_ingestion"

MINIO_CONTAINER_ENV = {
    "MINIO_ENDPOINT": os.environ.get("CONTAINER_MINIO_ENDPOINT", "http://minio:9000"),
    "MINIO_ACCESS_KEY": os.environ["MINIO_ACCESS_KEY"],
    "MINIO_SECRET_KEY": os.environ["MINIO_SECRET_KEY"],
    "LANDING_BUCKET": os.environ.get("LANDING_BUCKET", "landing"),
    "BRONZE_BUCKET": os.environ.get("BRONZE_BUCKET", "bronze"),
    "QUARANTINE_BUCKET": os.environ.get("QUARANTINE_BUCKET", "quarantine"),
}

PIPELINE_CONTAINER_ENV = {
    "POSTGRES_DSN": os.environ["CONTAINER_POSTGRES_DSN"],
}