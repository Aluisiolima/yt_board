from flask import Blueprint
from src.controller.channel_controller import route

router = Blueprint('router', __name__)
router.register_blueprint(route)

@router.route('/')
def home():
    return "hello world"

