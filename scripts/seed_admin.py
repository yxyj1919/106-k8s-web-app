import os
from app.main import create_app
from app.db import db
from app.models import User


def main():
    username = os.getenv('ADMIN_INIT_USERNAME', 'admin')
    password = os.getenv('ADMIN_INIT_PASSWORD', 'Admin123')

    app = create_app()
    with app.app_context():
        db.create_all()
        existing = User.query.filter_by(username=username).first()
        if existing:
            print(f"User '{username}' already exists; no changes.")
            return
        user = User(username=username, role='admin')
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        print(f"Created admin user '{username}' with default password.")


if __name__ == '__main__':
    main()