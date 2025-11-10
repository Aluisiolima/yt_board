import asyncio
from src.services.channel_services import ChannelServices 
from src.services.analise_diaria_channel_services import AnaliseDiariaChannelServices
from src.schema.analise_diaria_channel import AnaliseDiariaChannelSchema
from flask import request, jsonify, Blueprint, render_template

route = Blueprint('channel_controller', __name__, template_folder='../../templates')
channel_service = ChannelServices()
analise_service = AnaliseDiariaChannelServices()

@route.route('/channel/<string:channel_name>', methods=['GET'])
def get_channel_info(channel_name):
    data = asyncio.run(channel_service.get_info_channel(channel_name))
    
    channel_date = data[0].model_dump()
    channel_date['url'] = data[1]["snippet"]["thumbnails"]["high"]["url"]

    analises = asyncio.run(analise_service.get_analise(int(channel_date['id'])))
    channel_date['analise_diaria'] = [
        AnaliseDiariaChannelSchema.model_validate(a).model_dump()
        for a in analises
    ]

    return render_template('channel.html', channel=channel_date)
