from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, Boolean, ForeignKey
from app.entities.integration import Base

class IntegrationLog(Base):
    __tablename__ = "integration_logs"
    id             = Column(Integer, primary_key=True)
    org_id         = Column(Integer, nullable=False, index=True)
    integration_id = Column(Integer, ForeignKey("integrations.id", ondelete="CASCADE"))
    message        = Column(String, nullable=True)
    success        = Column(Boolean, default=True)
    timestamp      = Column(DateTime, default=datetime.utcnow)
