import streamlit as st
import pandas as pd
from src.preprocessing import metin_temizle
from src.models import modelleri_getir

st.set_page_config(page_title="MTH3190 - Müşteri Yorumları Analizi", layout="wide")

st.title("Müşteri Yorumları Duygu, Konu ve Aciliyet Sınıflandırma Sistemi")
st.caption("MTH3190 Proje 5.8 | Ilgın Ovağ & Ece Biricik")

@st.cache_resource
def veriyi_ve_modelleri_hazirla():
    df = pd.read_csv("data/musteri_yorumlari.csv")
    df["temiz_metin"] = df["metin"].apply(metin_temizle)

    duygu_model = modelleri_getir()["LinearSVC_Balanced"]
    duygu_model.fit(df["temiz_metin"], df["duygu"])

    konu_model = modelleri_getir()["LinearSVC_Balanced"]
    konu_model.fit(df["temiz_metin"], df["konu"])

    aciliyet_model = modelleri_getir()["LinearSVC_Balanced"]
    aciliyet_model.fit(df["temiz_metin"], df["aciliyet"])

    return df, duygu_model, konu_model, aciliyet_model

df, duygu_model, konu_model, aciliyet_model = veriyi_ve_modelleri_hazirla()

if "ornek_yorum" not in st.session_state:
    st.session_state.ornek_yorum = "Kredi kartımdan iki kez çekim yapılmış ERR-502 hatası aldım acil dönüş bekliyorum!"

tab1, tab2 = st.tabs(["Tekil Yorum Analizi (Canlı Demo)", "Toplu CSV Analizi"])

with tab1:
    if st.button("🎲 Rastgele Örnek Yorum Getir"):
        st.session_state.ornek_yorum = df["metin"].sample(1).iloc[0]

    kullanici_metni = st.text_area(
        "Müşteri Yorumunu veya Destek Talebini Girin (veya yukarıdan rastgele çekin):",
        key="ornek_yorum",
        height=110
    )

    esik = st.slider("Yüksek Aciliyet Karar Eşiği (Threshold):", 0.10, 0.90, 0.40, 0.05)

    if st.button("Analiz Et", type="primary"):
        if kullanici_metni.strip():
            temiz = metin_temizle(kullanici_metni)
            duygu = duygu_model.predict([temiz])[0]
            konu = konu_model.predict([temiz])[0]

            olasiliklar = aciliyet_model.predict_proba([temiz])[0]
            siniflar = list(aciliyet_model.classes_)
            yuksek_idx = siniflar.index("Yüksek")
            yuksek_olasilik = olasiliklar[yuksek_idx]

            if yuksek_olasilik >= esik:
                aciliyet_sonuc = "ACİL"
            else:
                aciliyet_sonuc = aciliyet_model.predict([temiz])[0]

            c1, c2, c3 = st.columns(3)
            c1.metric("Duygu Durumu", duygu)
            c2.metric("Talep Konusu", konu)
            c3.metric("Öncelik Durumu", aciliyet_sonuc, f"Yüksek Olasılığı: %{yuksek_olasilik*100:.1f}")

            st.info(f"**Ön İşleme Sonrası Metin:** `{temiz}`")
        else:
            st.warning("Lütfen analiz edilecek bir yorum girin.")

with tab2:
    st.write("Toplu müşteri yorumlarını içeren CSV dosyasını yükleyerek tek tıkla sınıflandırabilirsiniz (`metin` sütunu içermelidir).")
    yuklenen_dosya = st.file_uploader("CSV Dosyası Seçin", type=["csv"])
    if yuklenen_dosya is not None:
        veri = pd.read_csv(yuklenen_dosya)
        if "metin" in veri.columns:
            veri["temiz_metin"] = veri["metin"].astype(str).apply(metin_temizle)
            veri["Tahmin_Duygu"] = duygu_model.predict(veri["temiz_metin"])
            veri["Tahmin_Konu"] = konu_model.predict(veri["temiz_metin"])
            veri["Tahmin_Aciliyet"] = aciliyet_model.predict(veri["temiz_metin"])
            st.dataframe(veri[["metin", "Tahmin_Duygu", "Tahmin_Konu", "Tahmin_Aciliyet"]])
            csv_cikti = veri.to_csv(index=False).encode("utf-8-sig")
            st.download_button("Sonuçları CSV Olarak İndir", csv_cikti, "siniflandirilmis_yorumlar.csv", "text/csv")
        else:
            st.error("Yüklenen CSV dosyasında 'metin' adlı bir sütun bulunamadı.")