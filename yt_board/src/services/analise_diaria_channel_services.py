from src.model.analise_diaria_channel import AnaliseDiariaChannel
from src.infra.postgresql import PostgreSQL
from sqlalchemy import select
from datetime import datetime

class AnaliseDiariaChannelServices:
    
    async def create_channel(self, channel_data):
        try:
            connection = await PostgreSQL().get_session()
            
            async with connection as s:

                analise = AnaliseDiariaChannel(
                    channel_id=channel_data["channel_id"],
                    data_analise=datetime.utcnow(),  # <-- AQUI
                    qnt_escritos=channel_data["qnt_escritos"],
                    qnt_visualizacoes=channel_data["qnt_visualizacoes"],
                    qnt_videos=channel_data["qnt_videos"]
                )
                s.add(analise)
                await s.commit()
                await s.refresh(analise)
                return analise

        except Exception as e:
            print(f"Erro ao criar canal: {e}")
            
    async def get_analise(self, channel_id) -> list[AnaliseDiariaChannel]:
        try:
            connection = await PostgreSQL().get_session()
            
            async with connection as s:
                query = select(AnaliseDiariaChannel).where(AnaliseDiariaChannel.channel_id == channel_id)
                result = await s.execute(query)
                return result.scalars().fetchall()

        except Exception as e:
            print(f"Erro ao criar canal: {e}")
    