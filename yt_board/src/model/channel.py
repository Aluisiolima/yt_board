from src.model.base_model import BaseModel
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import BigInteger, String

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from src.model.analise_diaria_channel import AnaliseDiariaChannel

class Channel(BaseModel):
    __tablename__ = "channels"

    name: Mapped[str] = mapped_column(String(100), nullable=False)
    qnt_escritos: Mapped[int] = mapped_column(BigInteger, nullable=False, unique=True)
    qnt_visualizacoes: Mapped[int] = mapped_column(BigInteger, nullable=False)
    qnt_videos: Mapped[int] = mapped_column(BigInteger, nullable=False)
    
    analises_diarias: Mapped[list["AnaliseDiariaChannel"]] = relationship(
        "AnaliseDiariaChannel", back_populates="channel", cascade="all, delete-orphan"
    )