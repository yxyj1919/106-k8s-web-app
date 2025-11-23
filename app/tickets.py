from flask import Blueprint, render_template, request, redirect, url_for, session, flash, current_app
from app.models import Ticket, User
from app.db import db
from app.auth import login_required


tickets_bp = Blueprint('tickets', __name__, url_prefix='/tickets')


@tickets_bp.get('/')
@login_required
def list():
    q = request.args.get('q', '').strip()
    query = Ticket.query
    if q:
        query = query.filter(
            (Ticket.title.ilike(f'%{q}%')) | (Ticket.description.ilike(f'%{q}%'))
        )
    items = query.order_by(Ticket.created_at.desc()).limit(50).all()
    return render_template('tickets_list.html', tickets=items, q=q, pod_name=current_app.config['POD_NAME'])


@tickets_bp.get('/new')
@login_required
def new():
    return render_template('tickets_form.html', ticket=None, pod_name=current_app.config['POD_NAME'])


@tickets_bp.post('/')
@login_required
def create():
    title = request.form.get('title', '').strip()
    description = request.form.get('description', '').strip()
    priority = request.form.get('priority', 'normal')
    if not title:
        flash('Title is required', 'error')
        return redirect(url_for('tickets.new'))
    creator_id = session['user_id']
    ticket = Ticket(title=title, description=description, priority=priority, status='open', creator_id=creator_id, assignee_id=creator_id)
    db.session.add(ticket)
    db.session.commit()
    flash('Ticket created successfully', 'success')
    return redirect(url_for('tickets.detail', ticket_id=ticket.id))


@tickets_bp.get('/<int:ticket_id>')
@login_required
def detail(ticket_id: int):
    ticket = Ticket.query.get_or_404(ticket_id)
    return render_template('tickets_detail.html', ticket=ticket, pod_name=current_app.config['POD_NAME'])


@tickets_bp.get('/<int:ticket_id>/edit')
@login_required
def edit(ticket_id: int):
    ticket = Ticket.query.get_or_404(ticket_id)
    # Only admin or creator can edit
    if session.get('role') != 'admin' and session.get('user_id') != ticket.creator_id:
        flash('No permission to edit this ticket', 'error')
        return redirect(url_for('tickets.detail', ticket_id=ticket.id))
    return render_template('tickets_form.html', ticket=ticket, pod_name=current_app.config['POD_NAME'])


@tickets_bp.post('/<int:ticket_id>')
@login_required
def update(ticket_id: int):
    ticket = Ticket.query.get_or_404(ticket_id)
    if session.get('role') != 'admin' and session.get('user_id') != ticket.creator_id:
        flash('No permission to edit this ticket', 'error')
        return redirect(url_for('tickets.detail', ticket_id=ticket.id))
    ticket.title = request.form.get('title', ticket.title).strip()
    ticket.description = request.form.get('description', ticket.description).strip()
    ticket.priority = request.form.get('priority', ticket.priority)
    ticket.status = request.form.get('status', ticket.status)
    db.session.commit()
    flash('Ticket updated successfully', 'success')
    return redirect(url_for('tickets.detail', ticket_id=ticket.id))


@tickets_bp.post('/<int:ticket_id>/delete')
@login_required
def delete(ticket_id: int):
    ticket = Ticket.query.get_or_404(ticket_id)
    if session.get('role') != 'admin' and session.get('user_id') != ticket.creator_id:
        flash('No permission to delete this ticket', 'error')
        return redirect(url_for('tickets.detail', ticket_id=ticket.id))
    db.session.delete(ticket)
    db.session.commit()
    flash('Ticket deleted successfully', 'success')
    return redirect(url_for('tickets.list'))