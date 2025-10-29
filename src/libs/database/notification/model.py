from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, Enum
from sqlalchemy.sql import func

from src.libs.database.config import Base
from src.libs.rabbitmq.tasks.schemas import NotificationType


class Notification(Base):
    __tablename__ = 'notifications'

    id = Column(Integer, primary_key=True, autoincrement=True)
    type = Column(Enum(NotificationType), nullable=False)
    message = Column(Text, nullable=False)
    destination = Column(String(255), nullable=False)
    sent_at = Column(DateTime(timezone=True), server_default=func.now())
    is_failed = Column(Boolean, default=False)
