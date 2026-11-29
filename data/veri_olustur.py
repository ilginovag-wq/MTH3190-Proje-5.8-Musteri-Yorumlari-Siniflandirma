import pandas as pd
import random

random.seed(42)

ornekler = [
    ("Kargom 2 günde elime ulaştı, paketleme çok özenliydi teşekkürler.", "Olumlu", "Teslimat-Ürün", "Düşük"),
    ("Ürün kalitesi beklediğimden çok daha iyi çıktı, kesinlikle tavsiye ederim.", "Olumlu", "Teslimat-Ürün", "Düşük"),
    ("Müşteri hizmetleri sorunumu hemen çözdü, çok memnun kaldım.", "Olumlu", "Hesap-Erişim", "Düşük"),
    ("Faturam mail adresime anında gönderildi, sorunsuz alışveriş.", "Olumlu", "Fatura-Ödeme", "Düşük"),
    ("Uygulama çok hızlı çalışıyor, arayüzü gayet kullanışlı.", "Olumlu", "Teknik Hata", "Düşük"),
    ("Siparişim eksiksiz ve sağlam geldi, fiyat performans ürünü.", "Olumlu", "Teslimat-Ürün", "Düşük"),
    ("Kargo firması biraz geç getirdi ama ürün sağlam.", "Nötr", "Teslimat-Ürün", "Düşük"),
    ("Ürün fena değil, rengi fotoğraftakinden bir ton koyu.", "Nötr", "Teslimat-Ürün", "Düşük"),
    ("Fatura bilgilerimi güncellemek istiyorum, nasıl yapabilirim?", "Nötr", "Fatura-Ödeme", "Orta"),
    ("Şifre sıfırlama bağlantısı biraz geç geliyor.", "Nötr", "Hesap-Erişim", "Orta"),
    ("Uygulamada koyu mod seçeneği olsa daha güzel olur.", "Nötr", "Teknik Hata", "Düşük"),
    ("Kargom 12 gündür dağıtımda görünüyor ama hala teslim edilmedi!", "Olumsuz", "Teslimat-Ürün", "Orta"),
    ("Gelen ürün kırık ve çizik çıktı, iade süreci çok yavaş.", "Olumsuz", "Teslimat-Ürün", "Orta"),
    ("Kredi kartımdan iki kez ücret çekildi! Acil iade istiyorum!", "Olumsuz", "Fatura-Ödeme", "Yüksek"),
    ("Hesabıma izinsiz giriş yapılmış, şifremi değiştiremiyorum acil yardım!", "Olumsuz", "Hesap-Erişim", "Yüksek"),
    ("Ödeme adımında sistem sürekli hata veriyor, sipariş tamamlanmıyor.", "Olumsuz", "Teknik Hata", "Yüksek"),
    ("Kurumsal faturam yanlış kesilmiş, muhasebe için acil düzeltilmeli.", "Olumsuz", "Fatura-Ödeme", "Orta"),
    ("Uygulama açılır açılmaz çöküyor, hiçbir işlem yapamıyorum!", "Olumsuz", "Teknik Hata", "Yüksek"),
    ("Hesabım sebepsiz yere askıya alındı, içindeki bakiyeye erişemiyorum.", "Olumsuz", "Hesap-Erişim", "Yüksek"),
    ("Yanlış beden ürün gönderilmiş, değişim talep ediyorum.", "Olumsuz", "Teslimat-Ürün", "Orta"),
    ("Ödeme yaptım ama siparişim görünmüyor, para çekilmiş.", "Olumsuz", "Fatura-Ödeme", "Yüksek"),
    ("Kargom nerede kaldı ya, acil lazım bu hafta sonu!", "Olumsuz", "Teslimat-Ürün", "Orta"),
    ("Uygulama güncellemesinden sonra hesabıma giriş yapamıyorum.", "Olumsuz", "Hesap-Erişim", "Yüksek"),
]

ek_ifadeler = ["", " Lütfen dönüş yapın.", " Çok mağdur oldum.", " Teşekkür ederim.", " Beklemedeyim."]

veriler = []
for _ in range(600):
    metin, duygu, konu, aciliyet = random.choices(
        ornekler,
        weights=[10, 10, 8, 8, 8, 9, 6, 6, 5, 5, 5, 6, 6, 2, 2, 2, 4, 2, 2, 5, 2, 4, 2],
        k=1
    )[0]
    ek = random.choice(ek_ifadeler)
    veriler.append({"metin": metin + ek, "duygu": duygu, "konu": konu, "aciliyet": aciliyet})

df = pd.DataFrame(veriler)
df.to_csv("data/musteri_yorumlari.csv", index=False, encoding="utf-8-sig")
print("Veri seti oluşturuldu: 600 satır")
