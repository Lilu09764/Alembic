from dataBase import db_session
from models import Category, Transaction


categories = [
    "Default",
    "Groceries",
    "Crypto",
    "Salary",
    "Entertainment",
    "Utilities",
    "Medicine"
]

category_map = {}

for name in categories:
    cat = db_session.query(Category).filter_by(name=name).first()
    if not cat:
        cat = Category(name=name)
        db_session.add(cat)
        db_session.commit()
    category_map[name] = cat



transactions = db_session.query(Transaction).all()

for tx in transactions:
    if tx.category_id is None:

        if tx.type == 2:
            tx.category = category_map.get("Salary")
        elif tx.type == 1:
            tx.category = category_map.get("Default")
        db_session.add(tx)

db_session.commit()
print("Категории восстановлены и привязаны к транзакциям!")
