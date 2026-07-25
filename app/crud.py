import redis
import os
from sqlalchemy.orm import Session
import models, schemas

# Hardcoded Redis URL for now
redis_client = redis.from_url("redis://localhost:6379", protocol=2)
# Base62 characters — 62 possible characters per position
BASE62 = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

def encode_base62(num: int) -> str:
    """Convert a number to a Base62 short code"""
    if num == 0:
        return BASE62[0]
    
    result = []
    while num > 0:
        result.append(BASE62[num % 62])  # get remainder and map to character
        num //= 62                        # divide by 62 and repeat
    
    return ''.join(reversed(result))      # reverse because we built it backwards

def create_url(db: Session, url: schemas.URLCreate) -> models.URL:
    """Save a new URL to the database and generate its short code"""
    
    # First save with empty short code to get the auto-generated ID
    db_url = models.URL(original_url=str(url.original_url), short_code="")
    db.add(db_url)
    db.commit()
    db.refresh(db_url)
    
    # Use the ID to generate a unique Base62 short code
    short_code = encode_base62(db_url.id)
    db_url.short_code = short_code
    db.commit()
    db.refresh(db_url)
    
    return db_url

def get_url_by_short_code(db: Session, short_code: str) -> models.URL:
    """Get original URL — check Redis cache first, then PostgreSQL"""
    
    # Check Redis first — fast path
    cached_url = redis_client.get(short_code)
    if cached_url:
        # Found in cache — increment click count and return
        db_url = db.query(models.URL).filter(models.URL.short_code == short_code).first()
        if db_url:
            db_url.click_count += 1
            db.commit()
        return db_url
    
    # Not in cache — hit PostgreSQL
    db_url = db.query(models.URL).filter(models.URL.short_code == short_code).first()
    if db_url:
        # Store in Redis for next time — expires after 1 hour
        redis_client.setex(short_code, 3600, db_url.original_url)
        db_url.click_count += 1
        db.commit()
    
    return db_url