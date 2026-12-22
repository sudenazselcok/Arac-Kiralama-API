from sqlalchemy.orm import Session
import models , schemas

def listele (db : Session , marka:str | None ,
             gunluk_ucret : int | None ,
             musait : bool | None,
             model : str | None,
             min_ücret : int | None ,
             maks_ücret : int |None  ,
             search : int | None  ):
    sorgu=db.query(models.AracDB)

    if marka is not None :
        sorgu = sorgu.filter(
            models.AracDB.marka == marka 
        )

    if gunluk_ucret is not None :
        sorgu= sorgu.filter (
            models.AracDB.gunluk_ucret==gunluk_ucret
        )

    if musait  is not None :
            sorgu= sorgu.filter (
                models.AracDB.musait == musait
            )

    if model is not None :
                sorgu= sorgu.filter (
                    models.AracDB.model == model
                )
    if min_ücret is not None :
                sorgu= sorgu.filter (
                    models.AracDB.gunluk_ucret >= min_ücret
                )

    if maks_ücret is not None :
            sorgu= sorgu.filter (
                models.AracDB.gunluk_ucret <= maks_ücret
            )

    if search is not None :
         sorgu=sorgu.filter(
            sorgu = sorgu.filter(
   ( models.AracDB.marka.contains(search)) |
    (models.AracDB.model.contains(search))

)
         )
    return sorgu.all()

def premium(db):
    return db.query(models.AracDB).filter(
       ( models.AracDB.gunluk_ucret > 5000) &
       ( models.AracDB.musait == True)
    ).all()
     
def istatistik (db: Session , marka : int | None ) :
    sorgu=db.query(models.AracDB).filter(
                     models.AracDB.marka == marka 
                 )
    toplam=sorgu.count()
    if toplam== 0 :
     return "markaya ait araç bulunamadı"
    musait=sorgu.filter(models.AracDB.musait == True).count()
    kirada= sorgu.filter(models.AracDB.musait == False ).count
    return{
         "marka" : marka ,
         "toplam_arac": toplam ,
         "musait_arac": musait ,
         "kiradaki_arac": kirada ,
    }
           

def butce (db : Session , butce: int | None , gün : int | None ):
    maksimum_ucret = butce/gün

    return db.query(models.AracDB).filter(
         models.AracDB.gunluk_ucret <= maksimum_ucret,
         models.AracDB.musait == True 
    ).all()

def ekle(db: Session , arac : schemas.Arac):

    yeni= models.AracDB(
        marka=arac.marka ,
        model= arac.model,
        gunluk_ucret=arac.gunluk_ucret,
        musait=arac.musait
    )

    db.add(yeni)
    db.commit()
    db.refresh(yeni)

    return yeni 

def guncelle(db: Session , arac_id: int , yeni : schemas.AracGuncelle):
    arac=db.query(models.AracDB).filter(
        models.AracDB.id==arac_id
    ).first()

    if not arac :
        return {"hata":"arac bulunamadı"}

    if yeni.marka is not None :
        arac.marka = yeni.marka 

    if yeni.model is not None :
        arac.model = yeni.model 

    if yeni.gunluk_ucret is not None :
        arac.gunluk_ucret = yeni.gunluk_ucret

    if yeni.musait is not None :
        arac.musait=yeni.musait

    db.commit()
    db.refresh(arac)

    return arac 


def sil ( db : Session , arac_id : int ):
    arac=db.query(models.AracDB).filter(
        models.AracDB.id == arac_id
    ).first()
    if not arac:
        return {"hata": "araç bulunamadı "}
    db.delete(arac)
    db.commit()

def kirala(db: Session, arac_id: int, kiralama: schemas.Arac.kiralama):
    arac= db.query(models.AracDB).filter(
        models.AracDB.id == arac_id
    ).first()

    if not arac:
        return {"hata": "Araç bulunamadı"}
    if not arac.musait:
        return {"hata": "Araç müsait değil"}
    arac.musait = False
    db.commit()
    return{
        "musteri": kiralama.ad_soyad,
        "arac": f"{arac.marka} {arac.model}",
        "toplam_ucret": kiralama.gun_sayisi * arac.gunluk_ucret
    }