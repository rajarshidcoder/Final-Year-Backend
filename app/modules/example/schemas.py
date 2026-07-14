from app.modules.common.base_schemas import (
    CreateSchema,
    UpdateSchema,
    ResponseSchema
)


class ExampleCreate(CreateSchema):
    name: str


class ExampleUpdate(UpdateSchema):
    name: str | None = None


class ExampleResponse(ResponseSchema):
    name: str