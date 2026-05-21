from datetime import datetime
from sqlalchemy import UniqueConstraint, Index, Integer, ForeignKey, DateTime, text
from sqlalchemy.orm import Mapped, mapped_column

from models.news import News
from models.users import User
from models import Base


class Favorite(Base):
    """收藏表 ORM 模型（与SQL完全一致）"""
    __tablename__ = 'favorite'

    __table_args__ = (
        UniqueConstraint('user_id', 'news_id', name='user_news_unique'),
        Index('fk_favorite_user_idx', 'user_id'),
        Index('fk_favorite_news_idx', 'news_id'),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True,
        comment="收藏ID"
    )
    user_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey(User.id, ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
        comment="用户ID"
    )
    news_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey(News.id, ondelete="CASCADE", onupdate="CASCADE"),
        nullable=False,
        comment="新闻ID"
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        server_default=text('CURRENT_TIMESTAMP'),
        nullable=False,
        comment="收藏时间"
    )

    def __repr__(self):
        return (
            f"<Favorite(id={self.id}, user_id={self.user_id}, "
            f"news_id={self.news_id}, created_at={self.created_at})>"
        )