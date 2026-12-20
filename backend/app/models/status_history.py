from __future__ import annotations

from datetime import datetime
from uuid import UUID, uuid4

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    String,
    Text,
    Uuid,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class StatusHistory(Base):
    __tablename__ = "status_history"

    __table_args__ = (
        CheckConstraint(
            "old_status IS NULL OR old_status IN "
            "('submitted', 'under_review', 'verified', "
            "'assigned', 'in_progress', 'resolved', 'rejected', 'reopened')",
            name="ck_status_history_old_status"
        ),
        CheckConstraint(
            "new_status IN "
            "('submitted', 'under_review', 'verified', "
            "'assigned', 'in_progress', 'resolved', 'rejected', 'reopened')",
            name="ck_status_history_new_status"
        ),
        Index(
            "ix_status_history_complaint_created_at",
            "complaint_id",
            "created_at",
        ),
    )

    id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        primary_key=True,
        default=uuid4
    )

    complaint_id: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("complaints.id", ondelete="RESTRICT"),
        nullable=False
    )

    old_status: Mapped[str | None] = mapped_column(
        String(30),
        nullable=True
    )

    new_status: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    changed_by: Mapped[UUID] = mapped_column(
        Uuid(as_uuid=True),
        ForeignKey("users.id", ondelete="RESTRICT"),
        nullable=False
    )

    remarks: Mapped[str | None] = mapped_column(
        Text,
        nullable=True
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False
    )

    complaint: Mapped[Complaint] = relationship()

    changed_by_user: Mapped[User] = relationship()
