from enum import StrEnum

from pydantic import BaseModel


class EventSource(StrEnum):
    telegram = 'telegram'


class WebHookEventIn(BaseModel):

    source: EventSource
    event_type: str
    payload: dict
