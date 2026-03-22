# imports #
from app import app, db
from flask_login import UserMixin, LoginManager

# models #
class User(db.Model, UserMixin):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    current_name = db.Column(db.String(200), default='Ninu')
    current_german_pronouns = db.Column(db.String(200), default='Er/Dey') # Er/Ihm : Er/Dey : Dey/Dem : Sie/Dey : Sie/Ihr : Es/Ihm : Alle
    current_english_pronouns = db.Column(db.String(200), default='He/They') # He/Him : He/They : They/Them : She/They : It/Its : Any
    current_gender = db.Column(db.String(200), default='Demiboy') # Demiboy : Agender
    password = db.Column(db.String(200), default='Btd#k!ee23uMe')

class Visitor(db.Model):
    __tablename__ = 'visitors'
    id = db.Column(db.String(200), primary_key=True)
    tracker_id = db.Column(db.String(200), unique=True, nullable=False, index=True)
    visits = db.Column(db.Integer, nullable=False, default=0)
    device_name = db.Column(db.String(200))
    
# login manager #
login_manager = LoginManager()
login_manager.init_app(app)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(str(user_id))

# app context #
with app.app_context():
    user = User()
    db.session.add(user)
    #db.session.commit()
    db.create_all()