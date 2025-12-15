from typing import Protocol, Self, TypeVar


DBSession = TypeVar('DBSession')


class UoW(Protocol):
    """
    Контракт Unit of Work.

    Контракт определяет доступ к репозиториям через свойства - проперти.

    Управляет ключевыми точками транзакции:
        - Начало работы(вход).
        - Фиксация изменений.
        - Откат при ошибках(выход).

    Предоставляет доступ к репозиториям:
        -EventRepository

    Используется юз кейсами.
    """

    async def __aenter__(self) -> Self:
        pass

    async def commit(
        self
    ) -> None:
        ...

    async def rollback(
        self
    ) -> None:
        ...

    async def __aexit__(
        self,
        exc_type,
        exc,
        tb
    ) -> None:
        ...

    @property
    def events(self):  # TODO добавить аннотацию протокола эвентов.
        """Предоставляет репозиторий для работы с эвентами."""
        ...
