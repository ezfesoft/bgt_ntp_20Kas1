from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def home():
    return {"mesaj": "MERHABA API DUNYASI"}

@app.get("/selam/{isim}")
def selam(isim):
    return {"mesaj": f"Merhaba {isim}"}

@app.get("/topla")
def topla(a:int,b:int):
    return {"sonuc":a + b}



ogrenciler=["Ali","Ayşe","Veli","Fatma"]

@app.get("/ogrenciler")
def liste():
    return {"liste":ogrenciler}

notlar = []
@app.post("/not-ekle")
def not_ekle(veri:dict):
    notlar.append(veri)
    return {
        "durum":"eklendi",
        "veri":veri
    }

@app.get("/notlar")
def notlari_goster():
    return {"notlar":notlar}




