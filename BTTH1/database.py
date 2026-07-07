from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

URL = 'mysql+pymysql://root:khang30072007@localhost:3306/BTTH1'

engine = create_engine(URL)

SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()