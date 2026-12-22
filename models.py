from sqlalchemy import Boolean , Float , Integer , String
from sqlalchemy.orm import Mapped , mapped_column
from database import Base

class AracDB(Base):
    __tablename__= "araclar"

    id: Mapped[int] = mapped_column(Integer , primary_key= True )
    marka : Mapped[str] = mapped_column(String(30))
    model : Mapped[str] = mapped_column(String(50))
    gunluk_ucret : Mapped[float] = mapped_column(Float)
    musait  : Mapped[bool] = mapped_column(Boolean , default=True)

