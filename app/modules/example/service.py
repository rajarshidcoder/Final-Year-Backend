from sqlalchemy import select

from app.modules.common.base_service import BaseService
from app.modules.example.models import Example


class ExampleService(BaseService):

    async def get_all(self):
        result = await self.db.execute(
            select(Example)
        )
        return result.scalars().all()

    async def create(
        self,
        name: str
    ):
        example = Example(
            name=name
        )

        self.db.add(example)

        await self.db.commit()
        await self.db.refresh(example)

        return example