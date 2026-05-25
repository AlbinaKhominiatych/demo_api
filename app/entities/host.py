from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean, JSON
from app.entities.integration import Base

class CompromisedHost(Base):
    __tablename__ = "compromised_hosts"
    id          = Column(Integer, primary_key=True)
    org_id      = Column(Integer, nullable=False, index=True)
    hostname    = Column(String, nullable=False)
    ip_address  = Column(String, nullable=True)
    cred_type   = Column(String, nullable=False)
    status      = Column(String, nullable=False, default="active")
    metadata_   = Column(JSON, nullable=True)
    discovered_on = Column(DateTime, default=datetime.utcnow)
    resolved_on   = Column(DateTime, nullable=True)
