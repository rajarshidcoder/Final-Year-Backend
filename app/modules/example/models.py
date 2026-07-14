from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.modules.common.base_models import (
    Base,
    BaseModelMixin
)


class Example(
    Base,
    BaseModelMixin
):
    __tablename__ = "examples"

    name: Mapped[str] = mapped_column(
        String(255),
        nullable=False
    )