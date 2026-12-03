import streamlit as st
import pandas as pd
from src.preprocessing import metin_temizle
from src.models import modelleri_getir

st.set_page_config(page_title="MTH3190 - Müşteri Yorumları Analizi", layout="wide")

st.title("Müşteri Yorumları Duygu, Konu ve Aciliyet Sınıflandırma Sistemi")
st.caption("MTH3190 Proje 5.8 | Ilgın Ovağ & Ece Biricik")

@st.cache_resource
def modelleri_egit():
    df = pd.read_csv("data/musteri_yorumlari.csv")
    df["temiz_metin"] = df["metin"].apply(metin_temizle)
    duygu_m = modelleri_getir()["LinearSVC_Balanced"].fit(df["temiz_metin"], df["duygu"])
    konu_m = modelleri_getir()["LinearSVC_Balanced"].fit(df["temiz_metin"], df["konu"])
    acil_m = modelleri_getir()["LinearSVC_Balanced"].fit(df["temiz_metin"], df["aciliyet"])
    return duygu_m, konu_m, acil_m

duygu_model, konu_model, acil_model = modelleri_egit()

tab1, tab2 = st.tabs(["Tekil Yorum Analizi (Canlı Demo)", "Toplu CSV Analizi"])

with tab1:
    ornek = "Kredi kartımdan iki kez çekim yapılmış ERR-502 hatası aldım acil dönüş bekliyorum!"
    yorum = st.text_area("Müşteri Yorumunu veya Destek Talebini Girin:", value=ornek, height=110)
    esik = st.slider("Yüksek Aciliyet Karar Eşiği (Threshold):", 0.10, 0.90, 0.40, 0.05)

    if st.button("Analiz Et", type="primary"):
        temiz = metin_temizle(yorum)
        duygu = duygu_model.predict([temiz])[0]
        konu = konu_model.predict([temiz])[0]
        yuksek_idx = list(acil_model.classes_).index("Yüksek")
        yuksek_olasilik = float(acil_model.predict_proba([temiz])[0][yuksek_idx])
        durum = "ACİL MÜDAHALE (Yüksek)" if yuksek_olasilik >= esik else "Normal Öncelik"

        c1, c2, c3 = st.columns(3)
        c1.metric("Duygu Durumu", duygu)
        c2.metric("Talep Konusu", konu)
        c3.metric("Öncelik Durumu", durum, f"Olasılık: %{yuksek_olasilik*100:.1f}")

        st.info(f"**Ön İşleme Sonrası Metin:** `{temiz}`")

with tab2:
    yuklenen = st.file_uploader("Müşteri yorumları içeren CSV yükleyin ('metin' sütunu içermeli)", type=["csv"])
    if yuklenen is not None:
        veri = pd.read_csv(yuklenen)
        if "metin" in veri.columns:
            temiz_liste = veri["metin"].apply(metin_temizle)
            veri["Tahmin_Duygu"] = duygu_model.predict(temiz_liste)
            veri["Tahmin_Konu"] = konu_model.predict(temiz_liste)
            yuksek_idx = list(acil_model.classes_).index("Yüksek")
            veri["Yuksek_Aciliyet_Olasilik"] = acil_model.predict_proba(temiz_liste)[:, yuksek_idx].round(3)
            st.dataframe(veri, use_container_width=True)
        else:
            st.error("CSV dosyasında 'metin' isimli bir sütun bulunmalıdır.")