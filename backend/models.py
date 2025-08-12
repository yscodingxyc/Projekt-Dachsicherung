from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from .database import Base

class Arbeitgeber(Base):
    __tablename__ = "arbeitgeber"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    adresse = Column(String, nullable=False)
    plz = Column(String, nullable=False)
    ort = Column(String, nullable=False)
    email = Column(String, nullable=False, unique=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationship to Objekt
    objekte = relationship("Objekt", back_populates="arbeitgeber", cascade="all, delete-orphan")

class Objekt(Base):
    __tablename__ = "objekte"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)
    beschreibung = Column(String)
    arbeitgeber_id = Column(Integer, ForeignKey("arbeitgeber.id"), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationship to Arbeitgeber
    arbeitgeber = relationship("Arbeitgeber", back_populates="objekte")
