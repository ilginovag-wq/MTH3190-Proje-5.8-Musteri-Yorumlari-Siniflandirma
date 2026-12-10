# MTH3190 Proje 5.8: Müşteri Yorumları Duygu, Konu ve Aciliyet Sınıflandırma Sistemi

**MTH3190 Akıllı Bilgi Erişim Sistemleri ve Metin Analitiği Dersi** — Müşteri Yorumları ve Destek Taleplerini Türkçe doğal dil işleme (NLP) ve makine öğrenmesi yöntemleriyle **Duygu**, **Konu** ve **Aciliyet** boyutlarında otomatik olarak sınıflandıran üç görevli metin sınıflandırma ve karar destek sistemi.

**Ekip Üyeleri:**
* **Ilgın Ovağ** (23YÖBİ1052) - Ekip Lideri
* **Ece Biricik** (23YÖBİ1058) - Ekip Üyesi

---

## Gereksinimler ve Kurulum

* **Desteklenen Python Sürümü:** Python 3.10 veya üzeri

### 1. Depoyu Klonlama
```bash
git clone [https://github.com/ilginovag-wq/MTH3190-Proje-5.8-Musteri-Yorumlari-Siniflandirma.git](https://github.com/ilginovag-wq/MTH3190-Proje-5.8-Musteri-Yorumlari-Siniflandirma.git)
cd MTH3190-Proje-5.8-Musteri-Yorumlari-Siniflandirma
```

### 2. Sanal Ortam Oluşturma ve Aktifleştirme
**macOS / Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Gerekli Kütüphanelerin Kurulumu
```bash
pip install -r requirements.txt
```

---

## Çalıştırma Prosedürü

### 1. Canlı Web Demo Arayüzünü Başlatma (Streamlit)
Tekil yorum analizi (rastgele örnek çekme ve aciliyet eşik ayarı destekli) ve toplu CSV sınıflandırması için web arayüzünü başlatır:
```bash
streamlit run app.py
```
*(Alternatif olarak `python3 -m streamlit run app.py` komutu da kullanılabilir.)*

### 2. Deneysel Sonuçları ve Toplu Sınıflandırmayı Terminalden Çalıştırma
Model karşılaştırmalarını, eşik optimizasyonunu ve hata analizini `rapor_ciktilari/` klasörüne kaydetmek için:
```bash
python deney_ve_rapor.py
```

Komut satırından toplu CSV sınıflandırması yapmak için:
```bash
python toplu_siniflandir.py
```

---

## Proje Yapısı
* `data/musteri_yorumlari.csv`: 600 kayıtlık etiketli Türkçe müşteri yorumu ve destek talebi veri seti.
* `src/preprocessing.py`: Türkçe metin temizleme, olumsuzluk koruma ve varlık maskeleme (`<hata_kodu>`, `<tutar>`, `<siparis_no>`) modülü.
* `src/models.py`: TF-IDF (kelime & karakter n-gram) ve sınıflandırma modelleri (Logistic Regression, LinearSVC, MultinomialNB, Random Forest).
* `deney_ve_rapor.py`: Model karşılaştırma, ROC-AUC / Precision-Recall eşik optimizasyonu ve hata analizi betiği.
* `toplu_siniflandir.py`: Komut satırından toplu CSV sınıflandırma betiği.
* `app.py`: Etkileşimli Streamlit web arayüzü.
  
