from sqlalchemy import Column, Integer, String
from app.entities.integration import Base

class User(Base):
    __tablename__ = "users"
    id         = Column(Integer, primary_key=True)
    org_id     = Column(Integer, nullable=False)
    first_name = Column(String, nullable=False)
    last_name  = Column(String, nullable=False)
    email      = Column(String, nullable=False, unique=True)
