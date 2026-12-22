import argparse
import logging
import sys
import tempfile
from pathlib import Path

from etl.bronze.config import BronzeSettings
from etl.bronze.constants import EXIT_SUCCESS
from etl.bronze.storage import MinioStorageClient

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--batch-date", required=True)
    parser.add_argument("--source-type", required=True)
    parser.add_argument("--landing-prefix", required=True)
    parser.add_argument("--idempotency-key", required=True)
    args = parser.parse_args()

    settings = BronzeSettings()
    storage = MinioStorageClient(settings)
    keys = storage.list_mp4_keys(args.landing_prefix)
    logger.info("Found %d mp4 files under %s", len(keys), args.landing_prefix)

    for key in keys:
        with tempfile.TemporaryDirectory() as tmp_dir:
            local_path = Path(tmp_dir) / Path(key).name
            storage.download_from_landing(key, local_path)
            bronze_key = f"{args.batch_date}/{local_path.name}"
            storage.upload_to_bronze(local_path, bronze_key)
            logger.info("Copied %s to bronze/%s", key, bronze_key)

    return EXIT_SUCCESS


if __name__ == "__main__":
    sys.exit(main())