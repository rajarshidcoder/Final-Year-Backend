from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.modules.common.base_models import (
    Base,
    BaseModelMixin
)


class Resource(
    Base,
    BaseModelMixin
):
    __tablename__ = "resources"

    name: Mapped[str] = mapped_column(String(255),nullable=False)