from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.orm import relationship
from app.database import Base
import uuid

class Customer(Base):
    __tablename__ = "customers"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey("tenants.id"), nullable=False)
    phone = Column(String, index=True, nullable=False) # Unique per tenant logic handled in app or composite index
    name = Column(String, nullable=True)
    metadata_info = Column(JSONB, default={})

    tenant = relationship("Tenant", backref="customers")
