from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
import crud, models, schemas
from database import engine, get_db

# Create all database tables automatically
models.Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/shorten", response_model=schemas.URLResponse)
def shorten_url(url: schemas.URLCreate, db: Session = Depends(get_db)):
    """Takes a long URL and returns a shortened version"""
    db_url = crud.create_url(db=db, url=url)
    return db_url

@app.get("/{short_code}")
def redirect_url(short_code: str, db: Session = Depends(get_db)):
    """Redirects a short URL to the original long URL"""
    db_url = crud.get_url_by_short_code(db=db, short_code=short_code)
    if db_url is None:
        raise HTTPException(status_code=404, detail="URL not found")
    return RedirectResponse(url=db_url.original_url)