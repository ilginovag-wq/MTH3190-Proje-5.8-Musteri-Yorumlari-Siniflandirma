import pandas as pd
from src.preprocessing import metin_temizle
from src.models import modelleri_getir


def toplu_tahmin_yap(girdi_csv="data/musteri_yorumlari.csv", cikti_csv="rapor_ciktilari/toplu_siniflandirma_sonuclari.csv"):
    df = pd.read_csv(girdi_csv)
    df["temiz_metin"] = df["metin"].apply(metin_temizle)

    duygu_model = modelleri_getir()["LinearSVC_Balanced"].fit(df["temiz_metin"], df["duygu"])
    konu_model = modelleri_getir()["LinearSVC_Balanced"].fit(df["temiz_metin"], df["konu"])
    acil_model = modelleri_getir()["LinearSVC_Balanced"].fit(df["temiz_metin"], df["aciliyet"])

    yeni_yorumlar = [
        "Kredi kartımdan iki kez çekim yapılmış ERR-502 hatası aldım acil dönüş bekliyorum!",
        "Kargom 2 günde sağlam geldi paketleme çok özenliydi teşekkürler.",
        "Uygulama koyu mod fena değil ama arada yavaşlıyor.",
        "Hesabıma izinsiz giriş yapıldı şifremi değiştiremiyorum lütfen acil kapatın!",
    ]

    temiz_yeni = [metin_temizle(y) for y in yeni_yorumlar]
    duygular = duygu_model.predict(temiz_yeni)
    konular = konu_model.predict(temiz_yeni)

    acil_idx = list(acil_model.classes_).index("Yüksek")
    acil_olasilik = acil_model.predict_proba(temiz_yeni)[:, acil_idx]
    aciliyetler = ["Acil" if p >= 0.40 else "Normal" for p in acil_olasilik]

    sonuc_df = pd.DataFrame({
        "Yorum": yeni_yorumlar,
        "Temiz_Metin": temiz_yeni,
        "Tahmin_Duygu": duygular,
        "Tahmin_Konu": konular,
        "Acil_Olasilik": [round(float(p), 3) for p in acil_olasilik],
        "Oncelik_Durumu": aciliyetler,
    })

    sonuc_df.to_csv(cikti_csv, index=False)
    print("=== TOPLU SINIFLANDIRMA TEST ÇIKTISI ===")
    print(sonuc_df[["Yorum", "Tahmin_Duygu", "Tahmin_Konu", "Oncelik_Durumu"]].to_string(index=False))


if __name__ == "__main__":
    toplu_tahmin_yap()
