from app.dependencies.get_db import SessionLocal

def get_session_factory():
    return SessionLocal
