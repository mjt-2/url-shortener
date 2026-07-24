from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from .database import Base

# This class represents the 'urls' table in PostgreSQL
class URL(Base):
    __tablename__ = "urls"

    id = Column(Integer, primary_key=True, index=True)  # unique ID for each row
    original_url = Column(String, nullable=False)        # the long URL
    short_code = Column(String, unique=True, index=True) # the short code e.g. abc123
    click_count = Column(Integer, default=0)             # tracks how many times it was clicked
    created_at = Column(DateTime, server_default=func.now())  # timestamp