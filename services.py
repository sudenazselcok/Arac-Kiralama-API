from fastapi import HTTPException
from sqlalchemy import or_
from sqlalchemy.orm import Session

import models
import schemas


def listele(db: Session, marka=None, model=None, musait=None, min_ucret=None, maks_ucret=None, search=None):
    sorgu = db.query(models.AracDB)
    if marka is not None:
        sorgu = sorgu.filter(models.AracDB.marka == marka)
    if model is not None:
        sorgu = sorgu.filter(models.AracDB.model == model)
    if musait is not None:
        sorgu = sorgu.filter(models.AracDB.musait == musait)
    if min_ucret is not None:
        sorgu = sorgu.filter(models.AracDB.gunluk_ucret >= min_ucret)
    if maks_ucret is not None:
        sorgu = sorgu.filter(models.AracDB.gunluk_ucret <= maks_ucret)
    if search:
        sorgu = sorgu.filter(or_(models.AracDB.marka.contains(search), models.AracDB.model.contains(search)))
    return sorgu.all()


def premium(db: Session):
    return db.query(models.AracDB).filter(
        models.AracDB.gunluk_ucret > 5000, models.AracDB.musait.is_(True)
    ).all()


def istatistik(db: Session, marka: str):
    sorgu = db.query(models.AracDB).filter(models.AracDB.marka == marka)
    return {
        "marka": marka,
        "toplam_arac": sorgu.count(),
        "musait_arac": sorgu.filter(models.AracDB.musait.is_(True)).count(),
        "kiradaki_arac": sorgu.filter(models.AracDB.musait.is_(False)).count(),
    }


def butce(db: Session, butce: float, gun: int):
    return db.query(models.AracDB).filter(
        models.AracDB.gunluk_ucret <= butce / gun, models.AracDB.musait.is_(True)
    ).all()


def bul(db: Session, arac_id: int):
    arac = db.get(models.AracDB, arac_id)
    if arac is None:
        raise HTTPException(404, "Araç bulunamadı.")
    return arac


def ekle(db: Session, arac: schemas.Arac):
    yeni = models.AracDB(**arac.model_dump())
    db.add(yeni)
    db.commit()
    db.refresh(yeni)
    return yeni


def guncelle(db: Session, arac_id: int, yeni: schemas.AracGuncelle):
    arac = bul(db, arac_id)
    for alan, deger in yeni.model_dump(exclude_unset=True, exclude_none=True).items():
        setattr(arac, alan, deger)
    db.commit()
    db.refresh(arac)
    return arac


def sil(db: Session, arac_id: int):
    db.delete(bul(db, arac_id))
    db.commit()


def kirala(db: Session, arac_id: int, kiralama: schemas.Kiralama):
    arac = bul(db, arac_id)
    if not arac.musait:
        raise HTTPException(409, "Araç müsait değil.")
    arac.musait = False
    db.commit()
    return {
        "musteri": kiralama.ad_soyad,
        "arac": f"{arac.marka} {arac.model}",
        "toplam_ucret": kiralama.gun_sayisi * arac.gunluk_ucret,
    }
