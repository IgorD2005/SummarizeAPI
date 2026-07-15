from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from typing import List
import models
import schemas
from database import engine, get_db
from claude_client import summarize_text, classify_text

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="SummarizeAPI")

@app.post("/summarize", response_model=schemas.RequestResponse)
def summarize(request: schemas.TextRequest, db: Session = Depends(get_db)):
    result = summarize_text(request.text)
    db_request = models.Request(operation="summarize", input_text=request.text, result=result)
    db.add(db_request)
    db.commit()
    db.refresh(db_request)
    return db_request

@app.post("/classify", response_model=schemas.RequestResponse)
def classify(request: schemas.TextRequest, db: Session = Depends(get_db)):
    result = classify_text(request.text)
    db_request = models.Request(operation="classify", input_text=request.text, result=result)
    db.add(db_request)
    db.commit()
    db.refresh(db_request)
    return db_request

@app.get("/history", response_model=List[schemas.RequestResponse])
def get_history(db: Session = Depends(get_db)):
    return db.query(models.Request).order_by(models.Request.created_at.desc()).all()