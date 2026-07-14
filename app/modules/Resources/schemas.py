from app.modules.common.base_schemas import (
    CreateSchema,
    UpdateSchema,
    ResponseSchema
)


class ResourceCreate(CreateSchema):
    name: str


class ResourceUpdate(UpdateSchema):
    name: str | None = None


class ResourceResponse(ResponseSchema):
    name: str