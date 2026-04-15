import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
from flask_sqlalchemy import SQLAlchemy

from chatbot_engine import chatbot_response
from model.predict_engine import analyze_traffic


app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'

# ----------------------------
# DATABASE
# ----------------------------

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
db = SQLAlchemy(app)


class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100))
    username = db.Column(db.String(100), unique=True)

    email = db.Column(db.String(120), unique=True)
    password = db.Column(db.String(200))


# ----------------------------
# CREATE DATABASE
# ----------------------------

with app.app_context():
    db.create_all()


# ----------------------------
# FILE UPLOAD
# ----------------------------

UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


# ----------------------------
# LOGIN REQUIRED DECORATOR
# ----------------------------

def login_required(func):

    def wrapper(*args, **kwargs):

        if "user" not in session:
            return redirect(url_for("login"))

        return func(*args, **kwargs)

    wrapper.__name__ = func.__name__
    return wrapper


# ----------------------------
# REGISTER
# ----------------------------

@app.route("/register", methods=["GET","POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        hashed_password = generate_password_hash(password)

        new_user = User(
            name=name,
            username=username,
            email=email,
            password=hashed_password
        )

        db.session.add(new_user)
        db.session.commit()

        return redirect(url_for("login"))

    return render_template("register.html")


# ----------------------------
# LOGIN
# ----------------------------

@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):

            session["user"] = user.username
            return redirect(url_for("home"))

        else:
            return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


# ----------------------------
# LOGOUT
# ----------------------------

@app.route("/logout")
def logout():

    session.clear()
    return redirect(url_for("login"))


# ----------------------------
# HOME (UPLOAD DATASET)
# ----------------------------

@app.route("/", methods=["GET", "POST"])
@login_required
def home():

    if request.method == "POST":

        file = request.files["dataset"]

        if file:

            filename = secure_filename(file.filename)

            filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)

            file.save(filepath)

            # Analyze dataset
            result = analyze_traffic(filepath)

            # Store result
            session["analysis_result"] = result

            return redirect(url_for("dashboard"))

    return render_template("home.html")


# ----------------------------
# DASHBOARD
# ----------------------------

@app.route("/dashboard")
@login_required
def dashboard():

    result = session.get("analysis_result")

    if not result:
        return redirect(url_for("home"))

    return render_template("dashboard.html", result=result)


# ----------------------------
# PROFILE PAGE
# ----------------------------

@app.route("/profile")
@login_required
def profile():

    username = session["user"]

    user = User.query.filter_by(username=username).first()

    return render_template("profile.html", user=user)


# ----------------------------
# ABOUT PAGE
# ----------------------------

@app.route("/about")
@login_required
def about():

    return render_template("about.html")


# ----------------------------
# CHATBOT
# ----------------------------

@app.route("/chat", methods=["POST"])
@login_required
def chat():

    user_message = request.json.get("message")

    response = chatbot_response(user_message)

    return jsonify({"reply": response})


# ----------------------------
# RUN APP
# ----------------------------

if __name__ == "__main__":

    app.run(debug=True)