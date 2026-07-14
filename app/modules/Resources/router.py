import json
from pathlib import Path

from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db

from app.modules.common.responses import (
    error_response,
    success_response
)

from app.modules.Resources.schemas import (
    ResourceCreate
)

from app.modules.Resources.service import (
    ResourceService
)


router = APIRouter()


@router.get("/all")
async def get_resources():

    with open("app\\roadmaps\\folders.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    return success_response(
        data=data,
        message="Resources fetched successfully"
    )


@router.get("/{resource_name}")
async def get_resource(resource_name: str):
    with open("app\\roadmaps\\folders.json", "r", encoding="utf-8") as f:
        resources = json.load(f)

    if resource_name not in resources:
        return error_response(
            message="Resource not found",
            data={"name": resource_name}
        )

    file_path = Path("app") / "roadmaps" / resource_name / f"{resource_name}.json"

    if not file_path.exists():
        return error_response(
            message="Resource data file not found",
            data={"name": resource_name, "path": str(file_path)}
        )

    with file_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    return success_response(
        data=data,
        message="Resource fetched successfully"
    )


@router.get("/content/{resource_name}/{label}/{id}")
async def get_resource_content(resource_name: str, label: str, id: str | None = None):
    with open("app\\roadmaps\\folders.json", "r", encoding="utf-8") as f:
        resources = json.load(f)

    if resource_name not in resources:
        return error_response(
            message="Resource not found",
            data={"name": resource_name}
        )

    label = label.lower().replace(" ", "-")
    content_dir = Path("app") / "roadmaps" / resource_name / "content"

    if id.strip():
        file_name = f"{label}@{id}.md"
        file_path = content_dir / file_name
    else:
        matching_files = sorted(
            path for path in content_dir.glob("*.md")
            if path.name.startswith(f"{label}@")
        )

        if not matching_files:
            return error_response(
                message="Resource content file not found",
                data={"name": resource_name, "label": label}
            )

        file_path = matching_files[0]

    if not file_path.exists():
        return error_response(
            message="Resource content file not found",
            data={"name": resource_name, "path": str(file_path)}
        )

    content = file_path.read_text(encoding="utf-8")

    return success_response(
        data={
            "content": content
        },
        message="Resource content fetched successfully"
    )


@router.post("/")
async def create_resource(
    payload: ResourceCreate,
    db: AsyncSession = Depends(get_db)
):
    data = await ResourceService(
        db
    ).create(
        name=payload.name
    )

    return success_response(
        data=data,
        message="Resource created successfully"
    )