from datetime import datetime
from pydantic import BaseModel, ConfigDict


class PostBase(BaseModel):
    caption: str | None = None


class PostResponse(PostBase):
    id: str
    url: str
    file_type: str
    file_name: str
    created_at: datetime

    # Tell pydantic to treat SQLAlchemy models as dicts
    model_config = ConfigDict(from_attributes=True)


class FeedResponse(BaseModel):
    posts: list[PostResponse]
