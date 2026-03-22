# imports #
import uuid
import random

from flask_login import login_required, login_user
from app import app, db
from flask import render_template, request, redirect, url_for, make_response
from models import User, Visitor

# routes #
@app.route('/')
def home():
    user = User.query.first()
    # tracking #
    tracker_id = request.cookies.get("tracker_id")
    user_agent = request.headers.get("User-Agent")

    if tracker_id is None:
        tracker_id = str(uuid.uuid4())
        visitor = Visitor(id='t-'+str(random.randint(100000, 999999)), tracker_id=tracker_id, visits=1, device_name=user_agent)
        db.session.add(visitor)
        db.session.commit()

        response = make_response(render_template('index.html', user=user))
        response.set_cookie("tracker_id", tracker_id, max_age=60*60*24*365)
        return response
    
    visitor = Visitor.query.filter_by(tracker_id=tracker_id).first()

    if visitor is None:
        visitor = Visitor(id='t-'+str(random.randint(100000, 999999)), tracker_id=tracker_id, visits=1, device_name=user_agent)
        db.session.add(visitor)
    else:
        visitor.visits += 1
    
    db.session.commit()
    # end #
    return render_template("index.html", user=user)


@app.route('/login', methods=['GET', 'POST'])
def login():
    user = User.query.first()
    if request.method == 'POST':
        c_password = request.form.get('password')
        if user.password == c_password:
            login_user(user)
            return redirect(url_for('change'))
        else:
            print(c_password)
            print(user.password)
            return redirect(url_for('home'))
    return render_template("login.html")


@login_required
@app.route('/change', methods=['GET', 'POST'])
def change():
    user = User.query.first()
    # change name, pronouns and gender #
    if request.method == 'POST':
        new_name = request.form.get("name").strip()
        new_gender = request.form.get("gender").strip()
        new_english_pronouns = request.form.get("english_pronouns").strip()
        new_german_pronouns = request.form.get("german_pronouns").strip()
        user.current_name = new_name
        user.current_gender = new_gender
        user.current_german_pronouns = new_german_pronouns
        user.current_english_pronouns = new_english_pronouns
        db.session.commit()
        return redirect(url_for('home'))
    return render_template("change.html", user=user)


@login_required
@app.route('/visits')
def visits():
    visitors = Visitor.query.all()
    return render_template('visits.html', visitors=visitors)