from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.sql import func
from .database import Base
from sqlalchemy import Index

class Contact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True, index=True)

    phoneNumber = Column(String, nullable=True, index=True)
    email = Column(String, nullable=True, index=True)

    linkedId = Column(Integer, ForeignKey("contacts.id"), nullable=True)

    linkPrecedence = Column(String, default="primary")  # primary / secondary

    createdAt = Column(DateTime(timezone=True), server_default=func.now())
    updatedAt = Column(DateTime(timezone=True), onupdate=func.now())
    deletedAt = Column(DateTime(timezone=True), nullable=True)

Index("idx_email", Contact.email)
Index("idx_phone", Contact.phoneNumber)