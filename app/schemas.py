from pydantic import BaseModel, AnyHttpUrl
from datetime import datetime

class URLCreate(BaseModel):
    original_url: AnyHttpUrl  # AnyHttpUrl validates it's actually a proper URL

# What we send back to the user after shortening
class URLResponse(BaseModel):
    id: int
    original_url: str
    short_code: str
    click_count: int
    created_at: datetime

    class Config:
        orm_mode = True  # allows Pydantic to work with SQLAlchemy models