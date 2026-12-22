from sqlalchemy import create_engine
from sqlalchemy.orm import  DeclarativeBase , sessionmaker

engine= create_engine(
    "sqlite:///./araclar.db",
    connect_args={"check_same_thread" : False}
)

class Base(DeclarativeBase):
    pass

def tablolari_olustur():
    import models 
    Base.metadata.create_all(bind=engine , checkfirst=True )


SessionLocal = sessionmaker(bind=engine)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             