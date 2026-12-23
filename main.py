from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy.orm import Session

import schemas
import services
from database import SessionLocal, tablolari_olustur

tablolari_olustur()
app = FastAPI(title="Araç Kiralama API")


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


Db = Annotated[Session, Depends(get_db)]


@app.get("/araclar")
def araclari_listele(
    db: Db,
    marka: str | None = None,
    model: str | None = None,
    musait: bool | None = None,
    min_ucret: Annotated[float | None, Query(ge=0)] = None,
    maks_ucret: Annotated[float | None, Query(ge=0)] = None,
    search: str | None = None,
):
    if min_ucret is not None and maks_ucret is not None and min_ucret > maks_ucret:
        raise HTTPException(400, "Minimum ücret maksimum ücretten büyük olamaz.")
    return services.listele(db, marka, model, musait, min_ucret, maks_ucret, search)


@app.get("/araclar/butce")
def araclar_butce(db: Db, butce: Annotated[float, Query(gt=0)], gun: Annotated[int, Query(ge=1)]):
    return services.butce(db, butce, gun)


@app.get("/araclar/istatistik/{marka}")
def araclar_istatistik(marka: str, db: Db):
    return services.istatistik(db, marka)


@app.get("/araclar/premium")
def premium_araclar(db: Db):
    return services.premium(db)


@app.post("/araclar", status_code=201)
def arac_ekle(arac: schemas.Arac, db: Db):
    return services.ekle(db, arac)


@app.patch("/araclar/{arac_id}")
def arac_guncelle(arac_id: int, yeni: schemas.AracGuncelle, db: Db):
    return services.guncelle(db, arac_id, yeni)


@app.delete("/araclar/{arac_id}")
def arac_sil(arac_id: int, db: Db):
    services.sil(db, arac_id)
    return {"mesaj": "Araç silindi"}


@app.post("/kirala/{arac_id}")
def arac_kirala(arac_id: int, kiralama: schemas.Kiralama, db: Db):
    return services.kirala(db, arac_id, kiralama)
