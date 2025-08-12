from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

class ArbeitgeberBase(BaseModel):
    name: str
    adresse: str
    plz: str
    ort: str
    email: EmailStr

class ArbeitgeberCreate(ArbeitgeberBase):
    pass

class ArbeitgeberUpdate(BaseModel):
    name: Optional[str] = None
    adresse: Optional[str] = None
    plz: Optional[str] = None
    ort: Optional[str] = None
    email: Optional[EmailStr] = None

class ObjektBase(BaseModel):
    name: str
    beschreibung: Optional[str] = None

class ObjektCreate(ObjektBase):
    arbeitgeber_id: int

class ObjektUpdate(BaseModel):
    name: Optional[str] = None
    beschreibung: Optional[str] = None
    arbeitgeber_id: Optional[int] = None

class Objekt(ObjektBase):
    id: int
    arbeitgeber_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        orm_mode = True

class Arbeitgeber(ArbeitgeberBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    objekte: List[Objekt] = []
    
    class Config:
        orm_mode = True

# Error response schemas
class ErrorResponse(BaseModel):
    detail: str
    error_code: Optional[str] = None

class SuccessResponse(BaseModel):
    message: str
    success: bool = True
