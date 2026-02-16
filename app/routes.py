from flask import Blueprint, render_template, request, redirect, url_for
from app import db
from app.models import Note

main = Blueprint('main', __name__)

@main.route('/', methods = ['GET', 'POST'])
def index():
    if request.method == 'POST':
        content = request.form['content']
        if content:
            note = Note(content=content)
            db.session.add(note)
            db.session.commit()
        return redirect(url_for('main.index'))

    notes = Note.query.all()
    return render_template('index.html', notes=notes)