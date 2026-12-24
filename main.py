from flask import *
from sqlalchemy import *
from sqlalchemy.orm import *
from json import *
from flask_bcrypt import *

app = Flask(__name__, template_folder="dashboard")
bcrypt = Bcrypt(app)

Base = declarative_base()

class User(Base):
    __tablename__ = "Users"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    surname = Column(String)
    isAdmin = Column(Boolean, default=False)
    def __init__(self, name, surname, isAdmin, hashedPassword):
        self.name = name
        self.surname = surname
        self.isAdmin = isAdmin
        self.hashedPassword = hashedPassword

class book(Base):
    __tablename__= "Books"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    author = Column(String)
    publicationDate = Column(String)
    publisher = Column(String)

    def __init__(self, name, author, publicationDate, publisher):
        self.name = name
        self.author = author
        self.publicationDate = publicationDate
        self.publisher = publisher

@app.route('/login')
def loginPage():
    return render_template('index.html')

@app.route('/api/auth/register', methods=['POST'])
def register():
    #get request
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"detail": "request body must be valid JSON"}), 400

    #get data from json body from request
    username = (data.get("username") or "").strip()
    email = data.get("email") or ""
    password_hash = bcrypt.generate_password_hash(data.get("pw") or "")

    if not username or email or password_hash:
        return jsonify({"detail": "Username, email and password are required."}), 400
    return jsonify({"received_username": username})
@app.route('/api/auth/login', methods=['POST'])
def login():
    pass
