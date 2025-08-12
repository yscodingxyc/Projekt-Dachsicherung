from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from . import models, schemas
from typing import Optional

# Arbeitgeber CRUD
def get_arbeitgeber(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Arbeitgeber).offset(skip).limit(limit).all()

def get_arbeitgeber_by_id(db: Session, arbeitgeber_id: int):
    return db.query(models.Arbeitgeber).filter(models.Arbeitgeber.id == arbeitgeber_id).first()

def get_arbeitgeber_by_email(db: Session, email: str):
    return db.query(models.Arbeitgeber).filter(models.Arbeitgeber.email == email).first()

def create_arbeitgeber(db: Session, arbeitgeber: schemas.ArbeitgeberCreate):
    try:
        db_ag = models.Arbeitgeber(**arbeitgeber.dict())
        db.add(db_ag)
        db.commit()
        db.refresh(db_ag)
        return db_ag
    except IntegrityError:
        db.rollback()
        raise ValueError("Email already exists")

def update_arbeitgeber(db: Session, arbeitgeber_id: int, arbeitgeber_update: schemas.ArbeitgeberUpdate):
    db_ag = get_arbeitgeber_by_id(db, arbeitgeber_id)
    if not db_ag:
        return None
    
    update_data = arbeitgeber_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_ag, field, value)
    
    try:
        db.commit()
        db.refresh(db_ag)
        return db_ag
    except IntegrityError:
        db.rollback()
        raise ValueError("Email already exists")

def delete_arbeitgeber(db: Session, arbeitgeber_id: int):
    db_ag = get_arbeitgeber_by_id(db, arbeitgeber_id)
    if db_ag:
        db.delete(db_ag)
        db.commit()
        return True
    return False

# Objekt CRUD
def get_objekte(db: Session, skip: int = 0, limit: int = 100, arbeitgeber_id: Optional[int] = None):
    query = db.query(models.Objekt)
    if arbeitgeber_id:
        query = query.filter(models.Objekt.arbeitgeber_id == arbeitgeber_id)
    return query.offset(skip).limit(limit).all()

def get_objekt_by_id(db: Session, objekt_id: int):
    return db.query(models.Objekt).filter(models.Objekt.id == objekt_id).first()

def create_objekt(db: Session, objekt: schemas.ObjektCreate):
    # Verify arbeitgeber exists
    if not get_arbeitgeber_by_id(db, objekt.arbeitgeber_id):
        raise ValueError("Arbeitgeber not found")
    
    db_obj = models.Objekt(**objekt.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update_objekt(db: Session, objekt_id: int, objekt_update: schemas.ObjektUpdate):
    db_obj = get_objekt_by_id(db, objekt_id)
    if not db_obj:
        return None
    
    update_data = objekt_update.dict(exclude_unset=True)
    
    # Verify arbeitgeber exists if being updated
    if "arbeitgeber_id" in update_data:
        if not get_arbeitgeber_by_id(db, update_data["arbeitgeber_id"]):
            raise ValueError("Arbeitgeber not found")
    
    for field, value in update_data.items():
        setattr(db_obj, field, value)
    
    db.commit()
    db.refresh(db_obj)
    return db_obj

def delete_objekt(db: Session, objekt_id: int):
    db_obj = get_objekt_by_id(db, objekt_id)
    if db_obj:
        db.delete(db_obj)
        db.commit()
        return True
    return False
