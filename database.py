from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://student_management_project_user:OZ9Y0VVSVKvuIbiRiRIR5SyvSJo1wXt6@dpg-dcqc12142hec73b7s3mg-a.oregon-postgres.render.com/student_management_project"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

