
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker


db_url="mysql+pymysql://root:Yashu%401369@localhost:3306/fastapi_pract"
engine=create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)