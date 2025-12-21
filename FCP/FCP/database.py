from datetime import datetime, date
from email.mime import image
from FCP import db,app
from werkzeug.security import check_password_hash, generate_password_hash

#User
class User(db.Model):
    #__tablename__='User'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=True)
    password = db.Column(db.Text, nullable = True)
    phone = db.Column(db.String(100), nullable = True, default = 0)
    role = db.Column(db.Integer, nullable = False, default = 0)
    credit = db.Column(db.Integer, nullable = False, default = 0)
    otp = db.Column(db.String(10), nullable = True)
    ldap = db.Column(db.DateTime, nullable = False, default = datetime.now()) # Last Login Time
    registration = db.Column(db.DateTime, nullable = False, default = datetime.now()) # Registration date

    def check_password(self,value): 
        return check_password_hash(self.password,value)

#Project
class Project(db.Model):
    #__tablename__='Project'
    id = db.Column(db.Integer, primary_key=True)
    uid = db.Column(db.Integer, nullable=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    user = db.relationship('User', backref=db.backref('user', lazy=True))
    name = db.Column(db.String(100), nullable=True)
    description = db.Column(db.Text, nullable=True)
    standard = db.Column(db.String(100), nullable=True)
    calculation = db.Column(db.String(100), nullable=True)
    input = db.Column(db.Text, nullable=True)
    output = db.Column(db.Text, nullable=True)
    date = db.Column(db.DateTime, nullable=False, default=datetime.now())


''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
# ChangeLog *sequence-based* #major.minor[.build[.revision]] :> versioning

class Version(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    major = db.Column(db.Integer, nullable=True)
    minor = db.Column(db.Integer, nullable=True)
    build = db.Column(db.Integer, nullable=True)
    revision = db.Column(db.Integer, nullable=False)
    identifiers = db.Column(db.String(50), nullable=True)
    name = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text, nullable=False)
    date = db.Column(db.DateTime, nullable=False, default=datetime.now())

''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''

# create the database and the db table
app.app_context().push()
db.create_all()

# commit the changes
db.session.commit()
