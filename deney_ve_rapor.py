import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    classification_report,
    confusion_matrix,
    f1_score,
    precision_recall_curve,
    roc_auc_score,
)
from src.preprocessing import metin_temizle
from src.models import modelleri_getir

os.makedirs("rapor_ciktilari", exist_ok=True)

df = pd.read_csv("data/musteri_yorumlari.csv")
df["temiz_metin"] = df["metin"].apply(metin_temizle)

print("=== VERİ SETİ ÖZETİ ===")
print(f"Toplam Kayıt: {len(df)}")
print("\nDuygu Dağılımı:\n", df["duygu"].value_counts())
print("\nKonu Dağılımı:\n", df["konu"].value_counts())
print("\nAciliyet Dağılımı:\n", df["aciliyet"].value_counts())

X_train, X_test, y_train, y_test, idx_train, idx_test = train_test_split(
    df["temiz_metin"], df["duygu"], df.index, test_size=0.2, random_state=42, stratify=df["duygu"]
)

modeller = modelleri_getir()
sonuclar = []
en_iyi_model = None
en_iyi_f1 = -1
en_iyi_ad = ""

print("\n=== DUYGU SINIFLANDIRMA MODEL KARŞILAŞTIRMASI ===")
for ad, model in modeller.items():
    model.fit(X_train, y_train)
    tahmin = model.predict(X_test)
    macro_f1 = f1_score(y_test, tahmin, average="macro")
    weighted_f1 = f1_score(y_test, tahmin, average="weighted")
    sonuclar.append({"Model": ad, "Macro_F1": round(macro_f1, 4), "Weighted_F1": round(weighted_f1, 4)})
    print(f"{ad:22s} -> Macro F1: {macro_f1:.4f} | Weighted F1: {weighted_f1:.4f}")

    if macro_f1 > en_iyi_f1:
        en_iyi_f1 = macro_f1
        en_iyi_model = model
        en_iyi_ad = ad

sonuc_df = pd.DataFrame(sonuclar)
sonuc_df.to_csv("rapor_ciktilari/model_karsilastirma.csv", index=False)

y_pred_best = en_iyi_model.predict(X_test)
print(f"\n=== EN İYİ DUYGU MODELİ ({en_iyi_ad}) DETAYLI RAPOR ===")
print(classification_report(y_test, y_pred_best))

cm = confusion_matrix(y_test, y_pred_best, labels=en_iyi_model.classes_)
plt.figure(figsize=(6, 5))
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", xticklabels=en_iyi_model.classes_, yticklabels=en_iyi_model.classes_)
plt.title(f"Duygu Karmaşıklık Matrisi ({en_iyi_ad})")
plt.xlabel("Tahmin Edilen")
plt.ylabel("Gerçek")
plt.tight_layout()
plt.savefig("rapor_ciktilari/duygu_confusion_matrix.png", dpi=150)
plt.close()

Xk_train, Xk_test, yk_train, yk_test = train_test_split(
    df["temiz_metin"], df["konu"], test_size=0.2, random_state=42, stratify=df["konu"]
)
konu_modeli = modelleri_getir()["LinearSVC_Balanced"]
konu_modeli.fit(Xk_train, yk_train)
yk_pred = konu_modeli.predict(Xk_test)
print("\n=== KONU SINIFLANDIRMA (LinearSVC Balanced) RAPORU ===")
print(classification_report(yk_test, yk_pred))

Xa_train, Xa_test, ya_train, ya_test = train_test_split(
    df["temiz_metin"], df["aciliyet"], test_size=0.2, random_state=42, stratify=df["aciliyet"]
)
acil_modeli = modelleri_getir()["LinearSVC_Balanced"]
acil_modeli.fit(Xa_train, ya_train)

acil_idx = list(acil_modeli.classes_).index("Yüksek")
ya_bin = (ya_test == "Yüksek").astype(int)
ya_proba = acil_modeli.predict_proba(Xa_test)[:, acil_idx]

roc_auc = roc_auc_score(ya_bin, ya_proba)
precisions, recalls, thresholds = precision_recall_curve(ya_bin, ya_proba)
f1_scores = 2 * (precisions[:-1] * recalls[:-1]) / (precisions[:-1] + recalls[:-1] + 1e-9)
opt_idx = np.argmax(f1_scores)
opt_threshold = thresholds[opt_idx]

print(f"\n=== ACİL DURUM TESPİTİ & EŞİK OPTİMİZASYONU ===")
print(f"ROC-AUC Skoru       : {roc_auc:.4f}")
print(f"Varsayılan Eşik     : 0.5000 -> F1: {f1_score(ya_bin, (ya_proba >= 0.5).astype(int)):.4f}")
print(f"Optimal Eşik        : {opt_threshold:.4f} -> F1: {f1_scores[opt_idx]:.4f}")

hatalar = []
for idx, gercek, tahmin in zip(idx_test, y_test, y_pred_best):
    if gercek != tahmin:
        hatalar.append({
            "orijinal_metin": df.loc[idx, "metin"],
            "temiz_metin": df.loc[idx, "temiz_metin"],
            "gercek_duygu": gercek,
            "tahmin_duygu": tahmin,
        })

hata_df = pd.DataFrame(hatalar)
hata_df.to_csv("rapor_ciktilari/hata_analizi.csv", index=False)
print(f"\nToplam Hatalı Duygu Tahmini: {len(hata_df)} (rapor_ciktilari/hata_analizi.csv dosyasına kaydedildi)")
