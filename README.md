# MTH3190 Proje 5.8: Müşteri Yorumları Duygu, Konu ve Aciliyet Sınıflandırma Sistemi

**MTH3190 Akıllı Bilgi Erişim Sistemleri ve Metin Analitiği Dersi** — E-ticaret ve dijital hizmet platformlarına ulaşan Türkçe müşteri yorumlarını ve destek taleplerini doğal dil işleme (NLP) ve makine öğrenmesi yöntemleriyle **Duygu Durumu** (Olumlu, Olumsuz, Nötr), **Talep Konusu** (7 kategori) ve **Aciliyet Seviyesi** (Düşük, Orta, Yüksek) boyutlarında otomatik olarak sınıflandıran uçtan uca bir karar destek sistemidir. Proje; Türkçe karakter uyumlu metin ön işleme, olumsuzluk koruma, özel varlık maskeleme (`<HATA_KODU>`, `<URUN_KODU>`, `<SAYI>`), TF-IDF öznitelik çıkarımı ve eşik optimizasyonu içermektedir. Son kullanıcılar ve müşteri temsilcileri için Streamlit tabanlı etkileşimli bir web demo arayüzü sunulmaktadır.

**Ekip Üyeleri:**
- `23YÖBİ1052` — **Ilgın Ovağ** (Ekip Lideri)
- `23YÖBİ1058` — **Ece Biricik** (Ekip Üyesi)

---

## Ön Koşullar

- **Python:** `3.10` veya üzeri
- **Git:** Depoyu klonlamak için kurulu olmalıdır
- **Ek Sistem Bağımlılıkları (Varsa):** Yok

---

## Kurulum

1. Depoyu klonlayın ve proje dizinine girin:
   ```bash
   git clone [https://github.com/ilginovag-wq/MTH3190-Proje-5.8-Musteri-Yorumlari-Siniflandirma.git](https://github.com/ilginovag-wq/MTH3190-Proje-5.8-Musteri-Yorumlari-Siniflandirma.git)
   cd MTH3190-Proje-5.8-Musteri-Yorumlari-Siniflandirma
   ```

2. Sanal ortam oluşturun ve aktifleştirin:
   - **macOS / Linux:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
   - **Windows (PowerShell):**
     ```bash
     python -m venv venv
     venv\Scripts\Activate.ps1
     ```

3. Gerekli Python paketlerini yükleyin:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Ortam değişkenlerini ayarlayın (gerekiyorsa):
   - Bu projede harici bir API anahtarı veya `.env` dosyası gerekmemektedir.

---

## Veri ve Model Hazırlığı (Varsa)

- 600 kayıtlık etiketli Türkçe müşteri yorumu ve destek talebi veri seti (`data/musteri_yorumlari.csv`) doğrudan repoda yer almaktadır; ek bir indirme işlemi gerekmez.
- Veri setini sıfırdan yeniden üretmek isterseniz aşağıdaki betiği çalıştırabilirsiniz:
  ```bash
  python data/veri_olustur.py
  ```

---

## Çalıştırma Prosedürü

### 1. Canlı Web Demo Arayüzünü Başlatma (Streamlit)
Tekil yorum analizi (rastgele örnek çekme ve dinamik aciliyet eşik ayarı destekli) ve toplu CSV sınıflandırması için web arayüzünü başlatır:
```bash
streamlit run app.py
```
*(Alternatif olarak `python3 -m streamlit run app.py` komutu da kullanılabilir.)*

### 2. Deneysel Sonuçları ve Toplu Sınıflandırmayı Terminalden Çalıştırma
Model karşılaştırmalarını, eşik optimizasyonunu ve hata analizini `rapor_ciktilari/` klasörüne kaydetmek için:
```bash
python deney_ve_rapor.py
```

Komut satırından örnek yorumlar üzerinde toplu sınıflandırma testi çalıştırmak için:
```bash
python toplu_siniflandir.py
```

### Beklenen Çıktı
- **Streamlit Arayüzü (`app.py`):** Tarayıcıda `http://localhost:8501` adresinde açılır. *Tekil Yorum Analizi* sekmesinde duygu, konu, aciliyet tahmini, yüksek aciliyet olasılığı ve ön işleme sonrası metin görüntülenir; *Toplu CSV Analizi* sekmesinde CSV yüklenip sınıflandırılmış sonuçlar indirilebilir.
- **Deney ve Rapor Betiği (`deney_ve_rapor.py`):** `rapor_ciktilari/` klasörüne `model_karsilastirma.csv`, `hata_analizi.csv` ve `duygu_confusion_matrix.png` dosyalarını kaydeder.
- **Toplu Sınıflandırma (`toplu_siniflandir.py`):** Tahmin sonuçlarını konsolda gösterir ve `rapor_ciktilari/toplu_siniflandirma_sonuclari.csv` dosyasına yazar.

---

## Proje Yapısı

```text
MTH3190-Proje-5.8-Musteri-Yorumlari-Siniflandirma/
├── README.md
├── requirements.txt
├── .gitignore
├── app.py
├── deney_ve_rapor.py
├── toplu_siniflandir.py
├── data/
│   ├── musteri_yorumlari.csv
│   └── veri_olustur.py
├── rapor_ciktilari/
│   ├── duygu_confusion_matrix.png
│   ├── hata_analizi.csv
│   ├── model_karsilastirma.csv
│   └── toplu_siniflandirma_sonuclari.csv
└── src/
    ├── models.py
    └── preprocessing.py
```

- `data/musteri_yorumlari.csv`: 600 kayıtlık etiketli Türkçe müşteri yorumu ve destek talebi veri seti.
- `data/veri_olustur.py`: Sentetik Türkçe müşteri yorumu ve destek talebi veri setini oluşturan betik.
- `src/preprocessing.py`: Türkçe karakter uyumlu metin temizleme, olumsuzluk koruma ve varlık maskeleme (`<HATA_KODU>`, `<URUN_KODU>`, `<SAYI>`) modülü.
- `src/models.py`: TF-IDF (1-2 n-gram) öznitelik çıkarımı ve sınıflandırma modelleri (`MultinomialNB`, `LinearSVC`, `GradientBoosting`).
- `deney_ve_rapor.py`: Model karşılaştırma, ROC-AUC / Precision-Recall eşik optimizasyonu ve hata analizi betiği.
- `toplu_siniflandir.py`: Komut satırından toplu CSV sınıflandırma betiği.
- `app.py`: Etkileşimli Streamlit web demo arayüzü.
