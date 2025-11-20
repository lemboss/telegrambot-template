from sqlalchemy import BIGINT, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from ...database import Base
from ..utils import created_at

class User(Base):
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(BIGINT, primary_key=True)
    username: Mapped[str | None]
    firstname: Mapped[str | None]
    lastname: Mapped[str | None]
    name: Mapped[str | None]
    phone: Mapped[str | None] 
    referrer_id: Mapped[int | None] = mapped_column(BIGINT, ForeignKey("user.id"), nullable=True)
    vk_user_id: Mapped[int | None] = mapped_column(BIGINT)
    ok_user_id: Mapped[int | None] = mapped_column(BIGINT)
    ok_refresh: Mapped[str | None]
    registered_at: Mapped[datetime | None]
    created_at: Mapped[created_at]
    
    def __repr__(self) -> str:
        return (
            f"User.id={self.id}"
            f"  User.name={self.name}"
            f"  User.phone={self.phone}"
            f"  User.referrer_id={self.referrer_id}"
        )