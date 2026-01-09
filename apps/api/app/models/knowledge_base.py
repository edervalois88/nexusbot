from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from pgvector.sqlalchemy import Vector
from sqlalchemy.orm import relationship
from app.database import Base
import uuid

class KnowledgeBase(Base):
    __tablename__ = "knowledge_base"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey("tenants.id"), nullable=False)
    content = Column(String, nullable=False)
    embedding = Column(Vector(1536)) # OpenAI/Gemini embedding size
    source_filename = Column(String, nullable=True)

    tenant = relationship("Tenant", backref="knowledge_base_items")
