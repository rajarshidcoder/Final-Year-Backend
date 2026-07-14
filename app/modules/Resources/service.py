from sqlalchemy import select

from app.modules.common.base_service import BaseService
from app.modules.Resources.models import Resource


class ResourceService(BaseService):

    async def get_all(self):
        result = await self.db.execute(
            select(Resource)
        )
        return result.scalars().all()

    async def create(
        self,
        name: str
    ):
        resource = Resource(
            name=name
        )

        self.db.add(resource)

        await self.db.commit()
        await self.db.refresh(resource)

        return resource