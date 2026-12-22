from datetime import datetime

from sqlalchemy import DateTime, Index, String, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class RawApiResponse(Base):
    """One row per API call. Append-only: never update or delete these."""

    __tablename__ = "raw_api_response"

    id: Mapped[int] = mapped_column(primary_key=True)
    source: Mapped[str] = mapped_column(String(50))
    url: Mapped[str] = mapped_column(String(500))
    status_code: Mapped[int]
    fetched_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )
    payload: Mapped[dict] = mapped_column(JSONB)

    __table_args__ = (Index("ix_raw_api_response_url_fetched", "url", "fetched_at"),)