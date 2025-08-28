from fastapi import FastAPI, UploadFile, File, Depends
from sqlalchemy.orm import Session
from . import database, models, crud, utils, schemas
import shutil

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/healthz")
def health():
    return {"status": "ok"}

@app.get("/search", response_model=list[schemas.PickRecordBase])
def search_tote(container_id: str, db: Session = Depends(get_db)):
    return crud.get_picks_by_tote(db, container_id)

@app.post("/upload_csv")
def upload_csv(file: UploadFile = File(...), db: Session = Depends(get_db)):
    temp_path = f"/tmp/{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    utils.import_csv_to_db(db, temp_path)
    return {"status": "imported", "file": file.filename}

