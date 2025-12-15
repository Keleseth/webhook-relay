from typing import Protocol

from fastapi import HTTPException, status


class CreateEventUseCase:

    def __init__(
        self,
        event_repository
    ):
        self.event_repository = event_repository

    async def create_event(
        self,
        session,
        data: dict
    ) -> None:
        try:
            event = Event.create(data)
        except Exception as error: #кастомная доменная ошибка будет
            raise HTTPException(
                detail=str(error),
                status_code=status.HTTP_400_BAD_REQUEST
            )
        event_obj_data = self.event_repository.map_entity_to_data(
            entity=event
        )
        await self.event_repository.create_event(
            session=session,
            data=event_obj_data
        )
        try:
            await self.event_repository.commit()
        except RepositoryError as error: # кастомная ошибка
            self.event_repository.rollback()
            raise HTTPException(
                detail=str(error),
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


def create_event_use_case_factory(
    event_repository: Protocol
):
    return CreateEventUseCase(
        event_repository=event_repository
    )
