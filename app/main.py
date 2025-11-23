import os
import socket
from flask import Flask, render_template, redirect, url_for
from app.db import db
from app.models import User
from app.auth import auth_bp
from app.tickets import tickets_bp


def create_app():
    app = Flask(__name__)

    # Secret key for sessions (placeholder, override via env/Secret in K8s)
    app.config['SECRET_KEY'] = os.getenv('SESSION_SECRET', 'dev-secret')

    # Pod name display: prefer K8s-injected POD_NAME, fall back to hostname
    app.config['POD_NAME'] = os.getenv('POD_NAME') or socket.gethostname()

    # Database config: default to sqlite in instance dir for local dev; use env for Postgres
    base_dir = os.path.dirname(os.path.abspath(__file__))
    default_sqlite_path = os.path.join(base_dir, 'instance', 'app.db')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DB_URL') or ('sqlite:///' + default_sqlite_path)
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)

    # Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(tickets_bp)

    @app.route('/')
    def index():
        # Redirect to tickets if logged in; otherwise show landing
        return render_template('index.html', pod_name=app.config['POD_NAME'])

    @app.get('/healthz')
    def healthz():
        return {'status': 'ok'}

    @app.get('/readyz')
    def readyz():
        # In future, check DB connectivity and required resources
        return {'ready': True}

    # Bootstrap admin user if not exists
    with app.app_context():
        db.create_all()
        admin_username = os.getenv('ADMIN_INIT_USERNAME', 'admin')
        admin_password = os.getenv('ADMIN_INIT_PASSWORD')
        if admin_password:
            admin = User.query.filter_by(username=admin_username).first()
            if not admin:
                admin = User(username=admin_username, role='admin')
                admin.set_password(admin_password)
                db.session.add(admin)
                db.session.commit()

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', '8001')))