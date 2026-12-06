# 🩺 Diyabet 1 Yıllık İlerleme (Prognoz) Tahmini Web Uygulaması

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://diabetes-prediction-16.streamlit.app/)
![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange)

Bu proje, diyabet hastalarının mevcut demografik, fiziksel ve kan tahlili (serum) parametrelerini kullanarak **1 yıl sonraki hastalık ilerleme skorunu (25 – 346 aralığında)** tahmin eden ve kullanıcıların tarayıcı üzerinden etkileşime girebileceği bir makine öğrenmesi web uygulamasıdır.

🚀 **Canlı Demo Uygulaması:** [https://diabetes-prediction-16.streamlit.app/](https://diabetes-prediction-16.streamlit.app/)

---

## 📌 Proje Hakkında ve Özellikler

* **İnteraktif Web Arayüzü:** Streamlit kullanılarak geliştirilen kullanıcı dostu arayüz üzerinden modelin ihtiyaç duyduğu tüm klinik özellikler kolayca girilebilir.
* **Otomatik BMI Hesaplama & Değerlendirme:** Kullanıcıdan doğrudan Vücut Kitle İndeksi (BMI) değeri istemek yerine **Boy (cm)** ve **Kilo (kg)** bilgileri alınır; arka planda BMI otomatik hesaplanır ve Dünya Sağlık Örgütü (WHO) referans aralıklarına göre değerlendirme sunulur.
* **Girdi Doğrulama (Validation):** Tıbbi ve mantıksal sınırların dışındaki (negatif, aşırı düşük veya imkansız) değerlere karşı kullanıcıya anlamlı hata ve uyarı mesajları gösterilir.
* **Anlaşılır Prognoz Çıktısı:** Model tahmini hem `25 – 346` ölçeğinde sayısal ilerleme puanı, hem görsel ilerleme çubuğu hem de klinik düzey özeti (*Düşük / Orta / Yüksek İlerleme Beklentisi*) olarak sunulur.

---

## 📊 Veri Seti ve Model Mimarisi

* **Veri Seti:** `scikit-learn` kütüphanesinde yer alan **Diabetes Veri Seti** (`load_diabetes(scaled=False)`) kullanılmıştır. Veri seti 442 hastaya ait 10 temel klinik özelliği (Yaş, Cinsiyet, BMI, Ortalama Kan Basıncı ve 6 farklı kan tahlili/serum ölçümü) ve 1 yıl sonraki hastalık ilerleme skorunu içerir.
* **Ön İşleme ve Pipeline:** Eğitim ve test ayrımından (%80 Eğitim, %20 Test) sonra farklı birimlerdeki özelliklerin dengeli değerlendirilmesi için `StandardScaler` uygulanmış ve veri sızıntısını önlemek amacıyla `scikit-learn Pipeline` yapısı kurulmuştur.
* **Makine Öğrenmesi Modeli:** Serum değişkenleri arasındaki çoklu doğrusal bağlantıyı (multicollinearity) dengelemek amacıyla L2 düzenlileştirme uygulayan **Ridge Regresyon ($\alpha = 1.0$)** tercih edilmiştir.
  * **Ortalama Mutlak Hata (MAE):** `42.81` puan
  * **$R^2$ Skoru:** `0.45`

---

## 📁 Proje Dosya Yapısı

```text
diabetes-prediction/
├── app.py                          # Streamlit web arayüzü ve tahmin uygulaması
├── diyabet_ilerleme_modeli.pkl     # Eğitilmiş ve serileştirilmiş Ridge Regresyon pipeline modeli
├── requirements.txt                # Proje bağımlılıkları
└── README.md                       # Proje dokümantasyonu
```

---

## ⚙️ Yerel Ortamda Çalıştırma

Uygulamayı kendi bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyebilirsiniz:

1. **Depoyu klonlayın:**
   ```bash
   git clone https://github.com/iremcibelek/diabetes-prediction.git
   cd diabetes-prediction
   ```

2. **Gerekli kütüphaneleri yükleyin:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Streamlit uygulamasını başlatın:**
   ```bash
   streamlit run app.py
   ```

---

## ⚠️ Yasal Uyarı
Bu uygulama **Gazi Üniversitesi Teknoloji Fakültesi Bilgisayar Mühendisliği Bölümü - BMT 436 Yapay Zekaya Giriş** dersi kapsamında eğitim amaçlı geliştirilmiştir. Üretilen tahminler kesin tıbbi tanı veya tedavi tavsiyesi niteliği taşımaz.

---

**Geliştirici:** İrem CİBELEK