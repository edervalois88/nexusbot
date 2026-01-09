from sqlalchemy import Column, String
from sqlalchemy.dialects.postgresql import UUID, JSONB
from app.database import Base
import uuid

class Tenant(Base):
    __tablename__ = "tenants"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String, index=True)
    slug = Column(String, unique=True, index=True)
    config = Column(JSONB, default={})
    whatsapp_phone_id = Column(String, nullable=True)
