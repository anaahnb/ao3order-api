from datetime import datetime
from typing import Literal, Optional
from uuid import UUID

from pydantic import BaseModel, Field, field_validator, model_validator

from app.utils.ao3_url import parse_ao3_url

Status = Literal["reading", "plan_to_read", "finished", "dropped"]

def _normalize_url(url: Optional[str]) -> Optional[str]:
    if url is None:
        return None
    return parse_ao3_url(url)[1]


class WorkCreate(BaseModel):
    title: str = Field(min_length=1, max_length=300)
    author: Optional[str] = Field(None, max_length=200)
    ao3_url: str
    last_chapter_read: int = Field(0, ge=0)
    total_chapters: Optional[int] = Field(None, ge=1)
    summary: Optional[str] = Field(None, max_length=5000)
    status: Status = "reading"

    _normalize = field_validator("ao3_url")(_normalize_url)

    @model_validator(mode="after")
    def check_chapters(self):
        if self.total_chapters is not None and self.last_chapter_read > self.total_chapters:
            raise ValueError("O último capítulo lido não pode ser maior que o total de capítulos.")
        return self


class WorkUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, max_length=300)
    author: Optional[str] = Field(None, max_length=200)
    ao3_url: Optional[str] = None
    last_chapter_read: Optional[int] = Field(None, ge=0)
    total_chapters: Optional[int] = Field(None, ge=1)
    summary: Optional[str] = Field(None, max_length=5000)
    status: Optional[Status] = None

    _normalize = field_validator("ao3_url")(_normalize_url)

    @model_validator(mode="after")
    def check_chapters(self):
        if (
            self.total_chapters is not None
            and self.last_chapter_read is not None
            and self.last_chapter_read > self.total_chapters
        ):
            raise ValueError("O último capítulo lido não pode ser maior que o total de capítulos.")
        return self


class WorkOut(BaseModel):
    id: UUID
    title: str
    author: Optional[str]
    ao3_url: str
    ao3_work_id: int
    last_chapter_read: int
    total_chapters: Optional[int]
    summary: Optional[str]
    status: Status
    created_at: datetime
    updated_at: datetime
