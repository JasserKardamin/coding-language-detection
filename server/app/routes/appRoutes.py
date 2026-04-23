# app/routes/appRoutes.py

from flask import Blueprint, request, jsonify
from app.controllers.CodeAiController import handle_detection


bp = Blueprint('main', __name__)

@bp.route('/')
def home():
    return "testing my flask application"

@bp.route('/detect' , methods=['POST'])
def detect(): 
    return handle_detection()
