from datetime import date
from enum import Enum

from pydantic import BaseModel, Field


class SourceType(str, Enum):
    TIKTOK_CRAWLER = "tiktok_crawler"


class CrawlTargets(BaseModel):
    channels: list[str] = Field(default_factory=list)
    video_urls: list[str] = Field(default_factory=list)
    keywords: list[str] = Field(default_factory=list)


class CrawlRunRequest(BaseModel):
    batch_date: date
    source_type: SourceType = SourceType.TIKTOK_CRAWLER
    targets: CrawlTargets
    max_items: int = Field(default=20, ge=1, le=200)


class TriggerRunResponse(BaseModel):
    dag_run_id: str
    dag_state: str