from flask import Flask
from config import Config
from app.extenshions import *
import os
from flask_login import login_required, current_user
from app.models import User



def create_app():
    app = Flask(__name__, template_folder=os.path.abspath('templates'))
    app.config.from_object(Config)

    db.init_app(app)
    mail.init_app(app)
    login_manager.init_app(app)



    @login_manager.user_loader
    def user_loader(user_id):
        return User.query.get(int(user_id))
    

    @app.context_processor
    def inject_user():
        return dict(current_user = current_user)
    
    login_manager.login_view = "auth.login"

    from app.auth import auth
    from app.routes import bp
    app.register_blueprint(auth)
    app.register_blueprint(bp)

    
    with app.app_context():
        db.create_all()


    return app
