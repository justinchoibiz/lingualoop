from __future__ import annotations

from datetime import datetime, date
from sqlalchemy import (
    String,
    Integer,
    DateTime,
    Date,
    ForeignKey,
    Boolean,
    Float,
    Text,
    JSON,
)
from sqlalchemy.orm import Mapped, mapped_column
from lingualoop_backend.adapter.persistence.models.base import Base


class Memberships(Base):
    id: Mapped[str] = mapped_column(String, primary_key=True)
    tier_name: Mapped[str] = mapped_column(String, nullable=False)
    features: Mapped[dict | None] = mapped_column(JSON, nullable=True)


class Srsprofiles(Base):
    id: Mapped[str] = mapped_column(String, primary_key=True)
    profile_name: Mapped[str] = mapped_column(String, nullable=False)
    intervals: Mapped[str] = mapped_column(String, nullable=False)


class Workspaces(Base):
    id: Mapped[str] = mapped_column(String, primary_key=True)
    user_id: Mapped[str] = mapped_column(String, ForeignKey("users.id"), nullable=False)
    name: Mapped[str] = mapped_column(String, nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class Idioms(Base):
    id: Mapped[str] = mapped_column(String, primary_key=True)
    workspace_id: Mapped[str] = mapped_column(String, ForeignKey("workspaces.id"), nullable=False)
    text: Mapped[str] = mapped_column(Text, nullable=False)
    formality: Mapped[str | None] = mapped_column(String, nullable=True)
    audio_url: Mapped[str | None] = mapped_column(String, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)


class Translations(Base):
    id: Mapped[str] = mapped_column(String, primary_key=True)
    idiom_id: Mapped[str] = mapped_column(String, ForeignKey("idioms.id"), nullable=False)
    language_code: Mapped[str] = mapped_column(String, nullable=False)
    text: Mapped[str] = mapped_column(Text, nullable=False)


class Examplesentences(Base):
    id: Mapped[str] = mapped_column(String, primary_key=True)
    idiom_id: Mapped[str] = mapped_column(String, ForeignKey("idioms.id"), nullable=False)
    user_id: Mapped[str] = mapped_column(String, ForeignKey("users.id"), nullable=False)
    language_code: Mapped[str] = mapped_column(String, nullable=False)
    text: Mapped[str] = mapped_column(Text, nullable=False)
    is_ai_generated: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)


class Reviewitems(Base):
    id: Mapped[str] = mapped_column(String, primary_key=True)
    user_id: Mapped[str] = mapped_column(String, ForeignKey("users.id"), nullable=False)
    idiom_id: Mapped[str] = mapped_column(String, ForeignKey("idioms.id"), nullable=False)
    srs_level: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    next_review_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    last_reviewed_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    is_archived: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)


class Habittrackerentries(Base):
    id: Mapped[str] = mapped_column(String, primary_key=True)
    user_id: Mapped[str] = mapped_column(String, ForeignKey("users.id"), nullable=False)
    entry_date: Mapped[date] = mapped_column(Date, nullable=False)
    completed: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)


class Communitypacks(Base):
    id: Mapped[str] = mapped_column(String, primary_key=True)
    creator_id: Mapped[str] = mapped_column(String, ForeignKey("users.id"), nullable=False)
    title: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    price: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    is_public: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)


class Packidioms(Base):
    id: Mapped[str] = mapped_column(String, primary_key=True)
    pack_id: Mapped[str] = mapped_column(String, ForeignKey("communitypacks.id"), nullable=False)
    idiom_id: Mapped[str] = mapped_column(String, ForeignKey("idioms.id"), nullable=False)


class Userpacks(Base):
    id: Mapped[str] = mapped_column(String, primary_key=True)
    user_id: Mapped[str] = mapped_column(String, ForeignKey("users.id"), nullable=False)
    pack_id: Mapped[str] = mapped_column(String, ForeignKey("communitypacks.id"), nullable=False)
    subscribed_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
