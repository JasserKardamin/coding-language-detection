from flask import Flask

def create_app(code_ai_service=None):
    app = Flask(__name__)
    
    if code_ai_service:
        app.config["code_ai_service"] = code_ai_service

    from app.routes.appRoutes import bp
    app.register_blueprint(bp)

    return app