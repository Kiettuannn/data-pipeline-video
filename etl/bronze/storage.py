from pathlib import Path

import boto3

from etl.bronze.config import BronzeSettings
from etl.bronze.constants import MP4_EXTENSION, S3_SERVICE_NAME


class MinioStorageClient:
    def __init__(self, settings: BronzeSettings) -> None:
        self._settings = settings
        self._client = boto3.client(
            S3_SERVICE_NAME,
            endpoint_url=settings.minio_endpoint,
            aws_access_key_id=settings.minio_access_key,
            aws_secret_access_key=settings.minio_secret_key,
        )

    def list_mp4_keys(self, prefix: str) -> list[str]:
        paginator = self._client.get_paginator("list_objects_v2")
        keys: list[str] = []
        for page in paginator.paginate(Bucket=self._settings.landing_bucket, Prefix=prefix):
            for item in page.get("Contents", []):
                key = item["Key"]
                if key.endswith(MP4_EXTENSION):
                    keys.append(key)
        return sorted(keys)

    def download_from_landing(self, key: str, destination: Path) -> None:
        self._client.download_file(self._settings.landing_bucket, key, str(destination))

    def upload_to_bronze(self, source: Path, key: str) -> None:
        self._client.upload_file(str(source), self._settings.bronze_bucket, key)