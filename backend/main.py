from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from . import crud, models, schemas, database

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(
    title="Edgar API",
    description="API for managing Arbeitgeber and Objekte",
    version="1.0.0"
)

# Add CORS middleware for C# client
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check endpoint
@app.get("/health")
def health_check():
    return {"status": "healthy", "message": "Edgar API is running"}

# Arbeitgeber Endpoints
@app.get("/arbeitgeber", response_model=list[schemas.Arbeitgeber], tags=["Arbeitgeber"])
def read_arbeitgeber(skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    """Get all Arbeitgeber with pagination"""
    return crud.get_arbeitgeber(db, skip=skip, limit=limit)

@app.get("/arbeitgeber/{arbeitgeber_id}", response_model=schemas.Arbeitgeber, tags=["Arbeitgeber"])
def read_arbeitgeber_by_id(arbeitgeber_id: int, db: Session = Depends(database.get_db)):
    """Get a specific Arbeitgeber by ID"""
    arbeitgeber = crud.get_arbeitgeber_by_id(db, arbeitgeber_id)
    if not arbeitgeber:
        raise HTTPException(status_code=404, detail="Arbeitgeber nicht gefunden")
    return arbeitgeber

@app.post("/arbeitgeber", response_model=schemas.Arbeitgeber, tags=["Arbeitgeber"])
def create_arbeitgeber(arbeitgeber: schemas.ArbeitgeberCreate, db: Session = Depends(database.get_db)):
    """Create a new Arbeitgeber"""
    try:
        return crud.create_arbeitgeber(db, arbeitgeber)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/arbeitgeber/{arbeitgeber_id}", response_model=schemas.Arbeitgeber, tags=["Arbeitgeber"])
def update_arbeitgeber(arbeitgeber_id: int, arbeitgeber_update: schemas.ArbeitgeberUpdate, db: Session = Depends(database.get_db)):
    """Update an existing Arbeitgeber"""
    try:
        updated_arbeitgeber = crud.update_arbeitgeber(db, arbeitgeber_id, arbeitgeber_update)
        if not updated_arbeitgeber:
            raise HTTPException(status_code=404, detail="Arbeitgeber nicht gefunden")
        return updated_arbeitgeber
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/arbeitgeber/{arbeitgeber_id}", response_model=schemas.SuccessResponse, tags=["Arbeitgeber"])
def delete_arbeitgeber(arbeitgeber_id: int, db: Session = Depends(database.get_db)):
    """Delete an Arbeitgeber and all associated Objekte"""
    if not crud.delete_arbeitgeber(db, arbeitgeber_id):
        raise HTTPException(status_code=404, detail="Arbeitgeber nicht gefunden")
    return schemas.SuccessResponse(message="Arbeitgeber erfolgreich gelöscht")

# Objekt Endpoints
@app.get("/objekte", response_model=list[schemas.Objekt], tags=["Objekte"])
def read_objekte(skip: int = 0, limit: int = 100, arbeitgeber_id: int = None, db: Session = Depends(database.get_db)):
    """Get all Objekte with optional filtering by Arbeitgeber"""
    return crud.get_objekte(db, skip=skip, limit=limit, arbeitgeber_id=arbeitgeber_id)

@app.get("/objekte/{objekt_id}", response_model=schemas.Objekt, tags=["Objekte"])
def read_objekt_by_id(objekt_id: int, db: Session = Depends(database.get_db)):
    """Get a specific Objekt by ID"""
    objekt = crud.get_objekt_by_id(db, objekt_id)
    if not objekt:
        raise HTTPException(status_code=404, detail="Objekt nicht gefunden")
    return objekt

@app.post("/objekte", response_model=schemas.Objekt, tags=["Objekte"])
def create_objekt(objekt: schemas.ObjektCreate, db: Session = Depends(database.get_db)):
    """Create a new Objekt"""
    try:
        return crud.create_objekt(db, objekt)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.put("/objekte/{objekt_id}", response_model=schemas.Objekt, tags=["Objekte"])
def update_objekt(objekt_id: int, objekt_update: schemas.ObjektUpdate, db: Session = Depends(database.get_db)):
    """Update an existing Objekt"""
    try:
        updated_objekt = crud.update_objekt(db, objekt_id, objekt_update)
        if not updated_objekt:
            raise HTTPException(status_code=404, detail="Objekt nicht gefunden")
        return updated_objekt
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.delete("/objekte/{objekt_id}", response_model=schemas.SuccessResponse, tags=["Objekte"])
def delete_objekt(objekt_id: int, db: Session = Depends(database.get_db)):
    """Delete an Objekt"""
    if not crud.delete_objekt(db, objekt_id):
        raise HTTPException(status_code=404, detail="Objekt nicht gefunden")
    return schemas.SuccessResponse(message="Objekt erfolgreich gelöscht")

# Convenience endpoint to get all Objekte for a specific Arbeitgeber
@app.get("/arbeitgeber/{arbeitgeber_id}/objekte", response_model=list[schemas.Objekt], tags=["Arbeitgeber"])
def read_arbeitgeber_objekte(arbeitgeber_id: int, skip: int = 0, limit: int = 100, db: Session = Depends(database.get_db)):
    """Get all Objekte for a specific Arbeitgeber"""
    # Verify arbeitgeber exists
    if not crud.get_arbeitgeber_by_id(db, arbeitgeber_id):
        raise HTTPException(status_code=404, detail="Arbeitgeber nicht gefunden")
    return crud.get_objekte(db, skip=skip, limit=limit, arbeitgeber_id=arbeitgeber_id)
