from flask import Blueprint

router = Blueprint('router', __name__)

@router.route('/')
def home():
    return "Welcome to the Home Page"