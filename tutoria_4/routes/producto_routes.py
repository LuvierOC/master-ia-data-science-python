from flask import Blueprint, request, jsonify, abort
from database import SesionLocal
from models import Producto


Producto_bp = Blueprint("productos", __name__)


def get_db():
    db = SesionLocal()
    try:
        return db
    except:
        db.close()

