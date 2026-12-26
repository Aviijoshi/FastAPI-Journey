from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker,declarative_base
from .utils.settings import settings

Base = declarative_base()

engine = create_engine(url=settings.DB_CONNECTION)

LocalSession = sessionmaker(bind=engine)

def get_db():
    session = LocalSession()

    try:
        yield session
    finally:
        session.close()   


# Kyu use hota hai?
# API ko database me data ke saath kaam karna hota hai:
# - User create karna
# - Products read karna
# - Product update karna
# - Product delete karna
# - Login details save karna