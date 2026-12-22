import json
from pathlib import Path

import boto3

from etl.crawler.config import CrawlerSettings
from etl.crawler.constants import S3_SERVICE_NAME


class LandingStorageClient:
    def __init__(self, settings: CrawlerSettings) -> None:
        self._bucket = settings.landing_bucket
        self._client = boto3.client(
            S3_SERVICE_NAME,
            endpoint_url=settings.minio_endpoint,
            aws_access_key_id=settings.minio_access_key,
            aws_secret_access_key=settings.minio_secret_key,
        )

    def put_json(self, key: str, payload: list[dict]) -> None:
        self._client.put_object(
            Bucket=self._bucket,
            Key=key,
            Body=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            ContentType="application/json",
        )

    def upload_file(self, source: Path, key: str) -> None:
        self._client.upload_file(str(source), self._bucket, key)
