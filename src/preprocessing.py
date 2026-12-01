import re


KORUNACAK_KELIMELER = {
    "değil", "yok", "hiç", "asla", "maalesef", "ama", "fakat", "ancak",
    "lakin", "rağmen", "henüz", "hala", "hâlâ", "olmadı", "gelmedi",
    "yapamıyorum", "çalışmıyor", "açılmıyor", "tamamlanmıyor", "görünmüyor",
    "değiştiremiyorum", "erişemiyorum", "edilmedi", "kesilmiş", "kırık", "çizik"
}

BASIT_STOPWORDS = {
    "ve", "veya", "ile", "bir", "bu", "şu", "o", "da", "de", "ki",
    "mi", "mı", "mu", "mü", "için", "gibi", "kadar", "olarak", "çok",
    "daha", "en", "bile", "ya", "lütfen", "teşekkürler", "teşekkür", "ederim"
}


def turkce_kucuk_harf(metin: str) -> str:
    """Türkçe İ/I karakterlerini bozmadan küçük harfe çevirir."""
    metin = metin.replace("İ", "i").replace("I", "ı")
    return metin.lower()


def metin_temizle(metin: str) -> str:
    """
    Hata kodları, ürün/sipariş kodları ve sayıları özel etiketlere dönüştürür;
    noktalama işaretlerini temizlerken Türkçe olumsuzluk ifadelerini korur.
    """
    if not isinstance(metin, str):
        return ""

    
    metin = re.sub(r"\b(?:err|error|hata|code|kod)[-_\s:]?\d+\b", " <HATA_KODU> ", metin, flags=re.IGNORECASE)

    
    metin = re.sub(r"\b(?:sip|urun|ürün|kargo|tr|id)[-_\s:#]?\d{3,}\b", " <URUN_KODU> ", metin, flags=re.IGNORECASE)
    metin = re.sub(r"#\d+\b", " <URUN_KODU> ", metin)

    
    metin = re.sub(r"\b\d+(?:[.,]\d+)?\b", " <SAYI> ", metin)

    
    metin = turkce_kucuk_harf(metin)

    
    metin = re.sub(r"[^\w\s<>çğıöşü]", " ", metin)
    metin = re.sub(r"\s+", " ", metin).strip()

    
    kelimeler = []
    for k in metin.split():
        if k in KORUNACAK_KELIMELER or k not in BASIT_STOPWORDS:
            kelimeler.append(k)

    return " ".join(kelimeler)