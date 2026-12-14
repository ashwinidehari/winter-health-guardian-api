from sqlalchemy import Column, Integer, String
from database import Base

class Subscriber(Base):
    __tablename__="subscribers"
    id= Column(Integer, primary_key=True,index=True)
    name=Column(String)
    city=Column(String)
