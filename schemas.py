from pydantic import BaseModel , Field

class Arac(BaseModel):

    marka:str=Field(min_length=2 , max_length=30)
    model: str = Field(min_length=1, max_length=50)
    gunluk_ucret : float = Field(gt=0)
    musait : bool= True


class AracGuncelle(BaseModel):

    marka: str | None= None
    model : str | None=None
    gunluk_ucret : float | None =None
    musait: bool | None=None


class Kiralama (BaseModel):

    ad_soyad: str = Field(min_length=3)
    gun_sayisi : int = Field(ge=1 , le=30)