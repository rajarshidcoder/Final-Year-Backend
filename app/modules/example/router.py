from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.modules.common.responses import (
    success_response
)

from app.modules.example.schemas import (
    ExampleCreate
)

from app.modules.example.service import (
    ExampleService
)


router = APIRouter()


@router.get("/")
async def get_examples(
    db: AsyncSession = Depends(get_db)
):
    data = await ExampleService(
        db
    ).get_all()

    return success_response(
        data=data,
        message="Examples fetched successfully"
    )


@router.post("/")
async def create_example(
    payload: ExampleCreate,
    db: AsyncSession = Depends(get_db)
):
    data = await ExampleService(
        db
    ).create(
        name=payload.name
    )

    return success_response(
        data=data,
        message="Example created successfully"
    )