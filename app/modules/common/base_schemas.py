from datetime import datetime

from pydantic import BaseModel, ConfigDict


class BaseSchema(BaseModel):
    model_config = ConfigDict(
        from_attributes=True
    )


class CreateSchema(BaseSchema):
    pass


class UpdateSchema(BaseSchema):
    pass


class ResponseSchema(BaseSchema):
    id: int
    created_at: datetime
    updated_at: datetime