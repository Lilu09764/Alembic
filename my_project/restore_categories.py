from dataBase import db_session
from models import Category

categories = [
    "Default",
    "Groceries",
    "Crypto",
    "Salary",
    "Entertainment",
    "Utilities",
    "Medicine"
]

for name in categories:
    if not db_session.query(Category).filter_by(name=name).first():
        db_session.add(Category(name=name))

db_session.commit()
