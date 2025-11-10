from src.schema.base import Base
from pydantic import Field
from datetime import datetime

class AnaliseDiariaChannelSchema(Base):
    channel_id: int = Field(...)
    data_analise: datetime = Field(...)
    qnt_escritos: int = Field(...)
    qnt_visualizacoes: int = Field(...)
    qnt_videos: int = Field(...)
    
class AnaliseDiariaChannelIn(AnaliseDiariaChannelSchema):
    pass

class AnaliseDiariaChannelOut(AnaliseDiariaChannelSchema):
    pass

    
