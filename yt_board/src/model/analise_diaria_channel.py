from src.model.base_model import BaseModel
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import ForeignKey, BigInteger
from datetime import datetime

from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from src.model.channel import Channel

class AnaliseDiariaChannel(BaseModel):
    __tablename__ = "analises_diarias_channels"

    channel_id: Mapped[int] = mapped_column(ForeignKey("channels.id"), nullable=False)
    data_analise: Mapped[datetime] = mapped_column(nullable=False)
    qnt_escritos: Mapped[int] = mapped_column(BigInteger, nullable=False)

    qnt_visualizacoes: Mapped[int] = mapped_column(BigInteger, nullable=False)
    qnt_videos: Mapped[int] = mapped_column(BigInteger, nullable=False)

    channel: Mapped["Channel"] = relationship("Channel", back_populates="analises_diarias")