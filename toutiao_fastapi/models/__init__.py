from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from datetime import datetime
from sqlalchemy import DateTime
from typing import Optional


class Base(DeclarativeBase):
    __abstract__ = True  
