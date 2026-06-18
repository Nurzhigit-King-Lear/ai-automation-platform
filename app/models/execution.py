from datetime import datetime
from sqlalchemy import String, DateTime, ForeignKey, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.database.base import Base
from typing import Any
from datetime import datetime

class Execution(Base):
    __tablename__ = "executions"

    id: Mapped[int] = mapped_column(primary_key=True)
    workflow_id: Mapped[int] = mapped_column(ForeignKey("workflows.id"), nullable=False)
    status: Mapped[str] = mapped_column(String(50), default="pending")
    started_at: Mapped[datetime] = mapped_column(DateTime, nullable=True, default=None)
    finished_at: Mapped[datetime] = mapped_column(DateTime, nullable=True, default=None)
    logs: Mapped[list[Any]] = mapped_column(JSON, default=list)

    workflow = relationship("Workflow", back_populates="executions")