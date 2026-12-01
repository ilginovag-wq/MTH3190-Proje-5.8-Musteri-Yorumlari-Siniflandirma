from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.pipeline import Pipeline


def tfidf_olustur() -> TfidfVectorizer:
    """1-2 n-gram destekli TF-IDF vektörleştirici döndürür."""
    return TfidfVectorizer(
        ngram_range=(1, 2),
        min_df=2,
        max_features=5000,
        sublinear_tf=True
    )


def modelleri_getir() -> dict:
    """
    Katalog kapsamında karşılaştırılacak 4 temel modeli Pipeline olarak döndürür:
    1. MultinomialNB
    2. LinearSVC (Standart)
    3. LinearSVC (class_weight='balanced' + olasılık kalibrasyonu)
    4. GradientBoostingClassifier
    """
    modeller = {
        "MultinomialNB": Pipeline([
            ("tfidf", tfidf_olustur()),
            ("clf", MultinomialNB(alpha=0.5))
        ]),
        "LinearSVC_Standart": Pipeline([
            ("tfidf", tfidf_olustur()),
            ("clf", CalibratedClassifierCV(LinearSVC(random_state=42), cv=3))
        ]),
        "LinearSVC_Balanced": Pipeline([
            ("tfidf", tfidf_olustur()),
            ("clf", CalibratedClassifierCV(
                LinearSVC(class_weight="balanced", random_state=42), cv=3
            ))
        ]),
        "GradientBoosting": Pipeline([
            ("tfidf", tfidf_olustur()),
            ("clf", GradientBoostingClassifier(n_estimators=100, random_state=42))
        ]),
    }
    return modeller