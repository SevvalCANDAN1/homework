from datetime import datetime, timezone
from sqlalchemy import String, Text, DateTime, Integer
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base

class Makale(Base):
    __tablename__ = "makaleler"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    metin_icerigi: Mapped[str] = mapped_column(Text, nullable=False)
    eklenme_tarihi: Mapped[datetime] = mapped_column(
        DateTime,
        default=lambda: datetime.now(timezone.utc),
        nullable=False
    )

class Kelime(Base):
    __tablename__ = "kelimeler"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    kelime: Mapped[str] = mapped_column(String(100), nullable=False, index=True)
    turkce_anlam: Mapped[str] = mapped_column(String(200), nullable=False)
    zorluk_seviyesi: Mapped[int] = mapped_column(Integer, nullable=False)
    baglam_cumlesi: Mapped[str] = mapped_column(Text, nullable=True)
