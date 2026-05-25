from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean, JSON
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

class Integration(Base):
    __tablename__ = "integrations"
    id         = Column(Integer, primary_key=True)
    org_id     = Column(Integer, nullable=False, index=True)
    name       = Column(String, nullable=False)
    type_id    = Column(Integer, nullable=False)
    details    = Column(JSON, nullable=False)
    status     = Column(String, nullable=False, default="connected")
    paused     = Column(Boolean, default=False)
    created_by = Column(Integer, nullable=False)
    created_on = Column(DateTime, default=datetime.utcnow)
    updated_on = Column(DateTime, nullable=True)
    updated_by = Column(Integer, nullable=True)
