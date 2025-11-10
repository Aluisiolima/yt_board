import requests
from src.config import Settings
from src.infra.postgresql import PostgreSQL
from src.model.channel import Channel
from src.schema.channel import ChannelSchema
from src.services.analise_diaria_channel_services import AnaliseDiariaChannelServices
from sqlalchemy import select

class ChannelServices:
    def __init__(self):
        config = Settings()
        self.api_key = config.KEY
        self.analise_service = AnaliseDiariaChannelServices()
        
    async def get_info_channel(self, channel_name: str):
        search_url = "https://www.googleapis.com/youtube/v3/search"
        search_params = {
            "part": "snippet",
            "q": channel_name,
            "type": "channel",
            "key": self.api_key
        }

        response = requests.get(search_url, params=search_params)
        data = response.json()

        if not data["items"]:
            print("Nenhum canal encontrado.")
            exit()

        channel_id = data["items"][0]["snippet"]["channelId"]

        channel_url = "https://www.googleapis.com/youtube/v3/channels"
        channel_params = {
            "part": "snippet,statistics",
            "id": channel_id,
            "key": self.api_key
        }

        channel_response = requests.get(channel_url, params=channel_params)
        channel_data = channel_response.json()["items"][0]
        return (ChannelSchema.model_validate(await self.create_channel(channel_data)), channel_data,)


        
    async def create_channel(self, channel_data):
        try:
            connection = await PostgreSQL().get_session()
            date = {
                "name": channel_data["snippet"]["title"],
                "qnt_escritos": int(channel_data["statistics"]["subscriberCount"]),
                "qnt_visualizacoes": int(channel_data["statistics"]["viewCount"]),
                "qnt_videos": int(channel_data["statistics"]["videoCount"])
            }

            async with connection as s:
                query = select(Channel).where(Channel.name == date["name"])
                result = await s.execute(query)
                canal_existente = result.scalar_one_or_none()

                if canal_existente:
                    date['channel_id'] = canal_existente.id
                    await self.analise_service.create_channel(date)
                    return canal_existente

                canal = Channel(**date)
                s.add(canal)
                await s.commit()
                await s.refresh(canal)
                date['channel_id'] = canal.id
                await self.analise_service.create_channel(canal)
                return canal

        except Exception as e:
            print(f"Erro ao criar canal: {e}")
        
    