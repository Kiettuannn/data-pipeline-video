import argparse
import json
import logging
import subprocess
import sys
import tempfile
from pathlib import Path

from etl.crawler.config import CrawlerSettings
from etl.crawler.constants import (
    EXIT_SUCCESS,
    METADATA_FILENAME,
    YTDLP_FORMAT_MP4,
)
from etl.crawler.storage import LandingStorageClient

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--landing-prefix", required=True)
    parser.add_argument("--targets-json", required=True)
    args = parser.parse_args()

    targets = json.loads(args.targets_json)
    video_urls: list[str] = targets.get("video_urls", [])
    settings = CrawlerSettings()
    storage = LandingStorageClient(settings)
    items: list[dict] = []

    for url in video_urls:
        info = fetch_video_info(url)
        video_id = str(info["id"])
        items.append({"source_video_id": video_id, "source_url": url, "title": info.get("title")})
        with tempfile.TemporaryDirectory() as tmp_dir:
            output_path = Path(tmp_dir) / f"{video_id}.mp4"
            download_video(url, output_path)
            storage.upload_file(output_path, f"{args.landing_prefix}{video_id}.mp4")
            logger.info("Uploaded %s to landing/%s%s.mp4", url, args.landing_prefix, video_id)

    storage.put_json(f"{args.landing_prefix}{METADATA_FILENAME}", items)
    return EXIT_SUCCESS


def fetch_video_info(url: str) -> dict:
    completed = subprocess.run(
        ["yt-dlp", "--dump-single-json", "--no-download", url],
        capture_output=True,
        text=True,
        check=True,
    )
    return json.loads(completed.stdout)


def download_video(url: str, output_path: Path) -> None:
    subprocess.run(
        ["yt-dlp", "-f", YTDLP_FORMAT_MP4, "-o", str(output_path), url],
        check=True,
    )


if __name__ == "__main__":
    sys.exit(main())