from src.schema.base import Base
from src.schema.analise_diaria_channel import AnaliseDiariaChannelOut
from pydantic import Field

class ChannelSchema(Base):
    id: int = Field(...)
    name: str = Field(..., max_length=100)
    qnt_escritos: int = Field(...)
    qnt_visualizacoes: int = Field(...)
    qnt_videos: int = Field(...)
    
    analise_diaria: list[AnaliseDiariaChannelOut] = Field(default_factory=list)
    
class ChannelIn(ChannelSchema):
    pass

class ChannelOut(ChannelSchema):
    pass