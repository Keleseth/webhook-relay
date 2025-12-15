from contextlib import asynccontextmanager

from typing import AsyncIterator

from fastapi import FastAPI


from src.core.config import settings

# @asynccontextmanager
# async def lifespan(app: FastAPI) -> AsyncIterator[None]:
#     app.state.db_engine = None
#     try:
#         engine = create_async_engine(
#             url=settings.alembic_database_url
#         )
#         async with engine.begin() as _:
#             pass
#         app.state.db_engine = engine
#         yield
#     finally:
#         engine: AsyncEngine | None = getattr(app.state, 'db_engine', None)
#         if engine is not None:
#             await engine.dispose()


app = FastAPI(
    title='FastAPI template',
    version='1.0.0',
    # lifespan=lifespan
)


@app.get('/')
async def initial_check():
    return {'status': 'works'}
