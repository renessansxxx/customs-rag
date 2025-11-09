from sqlalchemy import Column, Integer, String, DateTime, JSON, Text, Date, Boolean
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True)
    filename = Column(String, nullable=False)
    doc_type = Column(String, nullable=False)  # public, internal
    source = Column(String)  # ТК ЕАЭС, ФТС, контракт и т.д.
    metadata_ = Column(JSON)
    minio_key = Column(String)
    date_created = Column(DateTime)
    date_effective = Column(Date)
    is_active = Column(Boolean, default=True)

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String, unique=True, nullable=False)
    role = Column(String, nullable=False)  # admin, lawyer, logistic, accountant
    password_hash = Column(String, nullable=False)
    is_active = Column(Boolean, default=True)
