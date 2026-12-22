from fastapi import Depends , FastAPI
from sqlalchemy.orm import Session
import schemas , services
from database import SessionLocal , tablolari_olustur


tablolari_olustur()

app=FastAPI(
    title="katmanlı araç kiralama apı "
)

def get_db():
    db=SessionLocal()
    yield db
    db.close

@app.get("/araclar")
def araclari_listele(marka:str | None = None ,
                     gunluk_ucret: int | None = None ,
                     musait : bool | None = None , 
                     model : str | None = None ,
                     min_ücret : int | None = None  ,
                     maks_ücret : int |None = None  ,
                     search : str | None = None , 
                     db: Session  = Depends(get_db)):
    return services.listele(db,marka , gunluk_ucret , musait , model , maks_ücret , min_ücret , search )
@app.get ("/araclar/butce")
def araclar_butce ( butce : str | None ,
                    gün : int | None ,
                         db : Session = Depends(get_db)):
    return services.butce(db,  butce , gün )
@app.get ("/araclar/istatistik/{marka}")
def araclar_istatistik (marka : str  |None ,
                         db : Session = Depends(get_db)):
    return services.istatistik(db,  marka )
@app.get("/araclar/premium")
def premium_arac_liste(db: Session = Depends(get_db)):
    return services.premium(db)
@app.get("/araclar")
def araclari_listele(db: Session = Depends (get_db)):
    return services.listele(db)

@app.post("/araclar", status_code=201)
def arac_ekle(arac: schemas.Arac, db : Session = Depends(get_db)):
    return services.ekle(db , arac)

@app.patch("/araclar/{arac_id}")
def arac_guncelle(
    arac_id : int ,
    yeni : schemas.AracGuncelle,
    db : Session = Depends(get_db)
):
    return services.guncelle(db , arac_id , yeni)

@app.delete("/araclar/{arac_id}")
def arac_sil(
    arac_id : int ,
    db: Session = Depends(get_db)
):
    services.sil(db , arac_id)
    return {"mesaj": "araç silindi"}

@app.post("/kirala/{arac_id}")
def arac_kirala(
    arac_id : int ,
    kiralama : schemas.Kiralama,
    db:Session=Depends(get_db)
):
    return services.kirala(db,arac_id , kiralama)