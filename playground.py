from dotenv import load_dotenv
from sqlalchemy.orm import DeclarativeBase,sessionmaker
from sqlalchemy import create_engine,text,Column,String,Integer
import os

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
#print(DATABASE_URL)

engine=create_engine(DATABASE_URL)
with engine.connect() as conn:
    version=conn.execute(text("SELECT version()")).scalar()
    print(f"connected to {version.split(',')[0]}")

class Base(DeclarativeBase):
    pass

class StudentDB(Base):
    __tablename__="student records"
    id=Column(String,primary_key=True)
    name=Column(String(50),nullable=False)
    age=Column(Integer,nullable=False)
    course=Column(String(50),nullable=False)
    marks=Column(Integer,nullable=False)
    email=Column(String,unique=True,nullable=False)


Base.metadata.create_all(bind=engine)
SessionLocal=sessionmaker(bind=engine)
db=SessionLocal()
if db.get(StudentDB,"S001")is None:
    db.add(StudentDB(id="S001",name="adi",age=24,course="langgraph",marks=98,email="adi@gmail.com"))
    db.commit()



for i in db.query(StudentDB).all():
    print(i.id,i.name,i.age,i.course)


stu=db.get(StudentDB,"S001")
stu.name="thor"
db.commit()
print(stu.name)


    