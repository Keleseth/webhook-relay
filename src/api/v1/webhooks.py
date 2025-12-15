from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.db.dependencies import get_async_session

router = APIRouter(
    prefix='/webhooks',
    tags='webhooks',
)


@router.post(
    '/',
    status_code=status.HTTP_200_OK
)
async def create_webhook_event(
    session: AsyncSession = Depends(get_async_session)
):
    await create_event()
