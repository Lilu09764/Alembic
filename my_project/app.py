from flask import Flask, render_template, request, redirect, session
from dataBase import db_session, init_db
from models import User, Category, Transaction
from datetime import datetime

app = Flask(__name__)
app.secret_key = "supersecretkey"

init_db()

@app.route("/")
def index():
    if "user_id" not in session:
        return redirect("/register")
    return redirect("/income")

@app.route("/register", methods=["GET", "POST"])
def get_register():
    if request.method == "GET":
        return render_template("register.html")

    name = request.form["name"].strip()
    surname = request.form["surname"].strip()
    password = request.form["password"].strip()
    email = request.form["email"].strip().lower()
    birth_date_str = request.form.get("birth_date")

    birth_date = None
    if birth_date_str:
        try:
            birth_date = datetime.strptime(birth_date_str, "%Y-%m-%d").date()
        except ValueError:
            return render_template("register.html", error="Invalid birth date format")

    if db_session.query(User).filter_by(email=email).first():
        return render_template("register.html", error="Email already registered")

    user = User(name=name, surname=surname, password=password, email=email, birth_date=birth_date)
    db_session.add(user)
    db_session.commit()

    session["user_id"] = user.id
    return redirect("/income")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("login.html")

    email = request.form["email"].strip().lower()
    password = request.form["password"].strip()

    user = db_session.query(User).filter_by(email=email, password=password).first()
    if not user:
        return render_template("login.html", error="Invalid credentials")

    session["user_id"] = user.id
    return redirect("/income")

@app.route("/income", methods=["GET"])
def income():
    if "user_id" not in session:
        return redirect("/login")

    user = db_session.query(User).get(session["user_id"])
    transactions = db_session.query(Transaction).filter_by(user_id=user.id, type=2).all()
    categories = db_session.query(Category).all()
    return render_template("income.html", transactions=transactions, user=user, categories=categories)

@app.route("/spend", methods=["GET"])
def spend():
    if "user_id" not in session:
        return redirect("/login")

    user = db_session.query(User).get(session["user_id"])
    transactions = db_session.query(Transaction).filter_by(user_id=user.id, type=1).all()
    categories = db_session.query(Category).all()
    return render_template("spend.html", transactions=transactions, user=user, categories=categories)

@app.route("/add_income", methods=["POST"])
def add_income():
    if "user_id" not in session:
        return redirect("/login")

    user = db_session.query(User).get(session["user_id"])
    amount = float(request.form["amount"])
    description = request.form.get("description", "")
    category_id = request.form.get("category_id")

    transaction = Transaction(
        user_id=user.id,
        amount=amount,
        description=description,
        type=2,
        category_id=int(category_id) if category_id else None
    )
    db_session.add(transaction)
    db_session.commit()
    return redirect("/income")

@app.route("/add_spend", methods=["POST"])
def add_spend():
    if "user_id" not in session:
        return redirect("/login")

    user = db_session.query(User).get(session["user_id"])
    amount = float(request.form["amount"])
    description = request.form.get("description", "")
    category_id = request.form.get("category_id")

    transaction = Transaction(
        user_id=user.id,
        amount=amount,
        description=description,
        type=1,
        category_id=int(category_id) if category_id else None
    )
    db_session.add(transaction)
    db_session.commit()
    return redirect("/spend")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)
