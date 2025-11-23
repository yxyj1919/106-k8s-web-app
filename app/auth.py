import functools
from flask import Blueprint, render_template, request, redirect, url_for, session, flash, current_app
from app.models import User
from app.db import db


auth_bp = Blueprint('auth', __name__)


def login_required(view):
    @functools.wraps(view)
    def wrapped(*args, **kwargs):
        if not session.get('user_id'):
            return redirect(url_for('auth.login'))
        return view(*args, **kwargs)
    return wrapped


def admin_required(view):
    @functools.wraps(view)
    def wrapped(*args, **kwargs):
        if session.get('role') != 'admin':
            flash('Admin privileges required', 'error')
            return redirect(url_for('tickets.list'))
        return view(*args, **kwargs)
    return wrapped


@auth_bp.get('/auth/login')
def login():
    return render_template('login.html', pod_name=current_app.config['POD_NAME'])


@auth_bp.post('/auth/login')
def login_post():
    username = request.form.get('username', '').strip()
    password = request.form.get('password', '')
    user = User.query.filter_by(username=username, is_active=True).first()
    if not user or not user.check_password(password):
        flash('Incorrect username or password', 'error')
        return redirect(url_for('auth.login'))
    session['user_id'] = user.id
    session['role'] = user.role
    flash('Logged in successfully', 'success')
    return redirect(url_for('tickets.list'))


@auth_bp.post('/auth/logout')
def logout():
    session.clear()
    flash('Logged out successfully', 'success')
    return redirect(url_for('auth.login'))


@auth_bp.get('/users/new')
@login_required
@admin_required
def users_new():
    return render_template('users_new.html', pod_name=current_app.config['POD_NAME'])


@auth_bp.post('/users')
@login_required
@admin_required
def users_create():
    username = request.form.get('username', '').strip()
    password = request.form.get('password', '')
    role = request.form.get('role', 'engineer')
    if not username or not password:
        flash('Username and password are required', 'error')
        return redirect(url_for('auth.users_new'))
    if User.query.filter_by(username=username).first():
        flash('Username already exists', 'error')
        return redirect(url_for('auth.users_new'))
    user = User(username=username, role=role)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    flash('User created successfully', 'success')
    return redirect(url_for('tickets.list'))