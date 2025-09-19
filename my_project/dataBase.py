from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

Base = declarative_base()
engine = create_engine("sqlite:///mydatabase.db", echo=True)
Session = sessionmaker(bind=engine)
db_session = Session()

def init_db():
    from models import User, Category, Transaction
    Base.metadata.create_all(bind=engine)
