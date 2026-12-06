import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Diyabet İlerleme Tahmini", page_icon="🩺", layout="centered")

@st.cache_resource
def model_yukle():
    return joblib.load("diyabet_ilerleme_modeli.pkl")

model = model_yukle()

st.title("🩺 Diyabet 1 Yıllık İlerleme (Prognoz) Tahmini")
st.markdown(
    "Mevcut fiziksel ve kan tahlili değerlerinizi girerek, makine öğrenmesi modeli ile "
    "**1 yıl sonraki hastalık ilerleme skorunu (25 – 346 aralığı)** tahmin edebilirsiniz."
)
st.info("ℹ️ **Not:** Elinde olmayan kan tahlili parametrelerini ortalama referans değerlerde bırakarak mevcut değerlerin etkisini test edebilirsin.")

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.subheader("Demografik ve Fiziksel")
    age = st.number_input("Yaş (Yıl)", min_value=0, max_value=120, value=25, step=1)
    cinsiyet_secim = st.selectbox("Cinsiyet", ["Kadın", "Erkek"])
    sex = 1.0 if cinsiyet_secim == "Kadın" else 2.0

    boy_cm = st.number_input("Boy (cm)", min_value=0.0, max_value=250.0, value=170.0, step=1.0)
    kilo_kg = st.number_input("Kilo (kg)", min_value=0.0, max_value=300.0, value=70.0, step=0.5)

    bp = st.number_input("Ortalama Kan Basıncı - BP (mm Hg)", min_value=0.0, max_value=200.0, value=90.0, step=1.0)
    s6 = st.number_input("Kan Şekeri / Glikoz - S6 (mg/dL)", min_value=0.0, max_value=400.0, value=95.0, step=1.0)

with col2:
    st.subheader("Kan Tahlili (Serum) Değerleri")
    s1 = st.number_input("Toplam Kolesterol - S1 (mg/dL)", min_value=0.0, max_value=500.0, value=185.0, step=1.0, help="Referans ortalama: ~189 mg/dL")
    s2 = st.number_input("LDL Kolesterol - S2 (mg/dL)", min_value=0.0, max_value=400.0, value=115.0, step=1.0, help="Referans ortalama: ~115 mg/dL")
    s3 = st.number_input("HDL Kolesterol - S3 (mg/dL)", min_value=0.0, max_value=150.0, value=50.0, step=1.0, help="Referans ortalama: ~50 mg/dL")
    s4 = st.number_input("Toplam Kolesterol / HDL Oranı - S4", min_value=0.0, max_value=15.0, value=4.0, step=0.1, help="Referans ortalama: ~4.0")
    s5 = st.number_input("Trigliserid Logaritmik Düzeyi - S5 (ltg)", min_value=0.0, max_value=10.0, value=4.6, step=0.1, help="Referans ortalama: ~4.64")

st.divider()

if st.button("📈 1 Yıllık İlerleme Skorunu Hesapla", use_container_width=True, type="primary"):
    hatalar = []

    # Hatalı ve mantıksız değer kontrolleri
    if age < 5 or age > 110:
        hatalar.append("Lütfen 5 ile 110 arasında geçerli bir yaş giriniz.")
    if boy_cm < 80.0 or boy_cm > 230.0:
        hatalar.append("Lütfen 80 cm ile 230 cm arasında geçerli bir boy giriniz.")
    if kilo_kg < 20.0 or kilo_kg > 250.0:
        hatalar.append("Lütfen 20 kg ile 250 kg arasında geçerli bir kilo giriniz.")
    if bp < 40.0 or bp > 180.0:
        hatalar.append("Ortalama kan basıncı (BP) 40 ile 180 mm Hg arasında olmalıdır.")
    if s6 < 40.0 or s6 > 350.0:
        hatalar.append("Kan şekeri (S6) değeri 40 ile 350 mg/dL arasında olmalıdır.")
    if s1 <= 50.0 or s2 <= 20.0 or s3 <= 10.0:
        hatalar.append("Kolesterol değerleri (S1, S2, S3) tıbbi alt sınırların altında olamaz.")
    if s4 <= 0.5 or s5 <= 1.0:
        hatalar.append("S4 (Kolesterol/HDL oranı) ve S5 (Trigliserid) değerleri geçerli aralıkta olmalıdır.")

    # Boy ve kilodan otomatik BMI hesabı ve kontrolü
    bmi = 0.0
    if not hatalar:
        boy_m = boy_cm / 100.0
        bmi = kilo_kg / (boy_m ** 2)
        if bmi < 12.0 or bmi > 65.0:
            hatalar.append(f"Girilen boy ve kiloya göre hesaplanan BMI ({bmi:.1f}) tıbbi sınırların (12 – 65) dışındadır. Lütfen değerleri kontrol ediniz.")

    if hatalar:
        for h in hatalar:
            st.error(f"❌ **Hatalı Girdi:** {h}")
    else:
        girdi_df = pd.DataFrame([{
            "age": float(age),
            "sex": float(sex),
            "bmi": float(bmi),
            "bp": float(bp),
            "s1": float(s1),
            "s2": float(s2),
            "s3": float(s3),
            "s4": float(s4),
            "s5": float(s5),
            "s6": float(s6)
        }])

        tahmin_skoru = model.predict(girdi_df)[0]
        gorunen_skor = max(25.0, min(346.0, tahmin_skoru))
        yuzdelik_oran = int(((gorunen_skor - 25.0) / (346.0 - 25.0)) * 100)

        # BMI Sınıflandırması ve Öneri Belirleme
        if bmi < 18.5:
            bmi_sinif = "Zayıf (Düşük Kilolu)"
            bmi_oneri = "Dengeli ve yeterli kalori/protein alımı için bir beslenme uzmanına danışmanız faydalı olabilir."
        elif bmi < 25.0:
            bmi_sinif = "Normal Kilolu"
            bmi_oneri = "Vücut kitle indeksiniz ideal aralıktadır. Mevcut beslenme ve düzenli egzersiz alışkanlıklarınızı korumanız önerilir."
        elif bmi < 30.0:
            bmi_sinif = "Fazla Kilolu"
            bmi_oneri = "Hafif kilo kontrolü ve haftalık düzenli yürüyüş/egzersiz, insülin direncini azaltarak diyabet seyrini olumlu etkiler."
        else:
            bmi_sinif = "Obezite Sınıfı"
            bmi_oneri = "Kilo yönetimi diyabet kontrolünde en kritik faktörlerden biridir; hekim ve diyetisyen eşliğinde beslenme planı oluşturmanız önerilir."

        st.subheader("📊 1 Yıllık Prognoz Tahmin Sonucu")

        res_col1, res_col2 = st.columns(2)
        res_col1.metric(label="Hesaplanan Vücut Kitle İndeksi (BMI)", value=f"{bmi:.1f} kg/m²", delta=bmi_sinif, delta_color="off")
        res_col2.metric(label="Tahmini İlerleme Skoru (25 – 346 Ölçeği)", value=f"{gorunen_skor:.1f} Puan")

        st.progress(yuzdelik_oran)

        # BMI Değerlendirme ve Öneri Kutusu
        st.info(f"⚖️ **BMI Değerlendirmesi ({bmi_sinif}):** {bmi_oneri}")

        # Diyabet İlerleme Değerlendirmesi
        if gorunen_skor < 110:
            st.success("🟢 **Düşük İlerleme Beklentisi:** Mevcut parametreler 1 yıl içinde hastalığın stabil ve yavaş seyredeceğine işaret etmektedir.")
        elif gorunen_skor < 190:
            st.warning("🟡 **Orta Düzey İlerleme Beklentisi:** Mevcut parametreler orta seviyede bir ilerleme riskine işaret etmektedir. Düzenli takip önemlidir.")
        else:
            st.error("🔴 **Yüksek İlerleme Beklentisi:** Mevcut parametreler 1 yıl içinde belirgin bir ilerleme riskine işaret etmektedir. Hekim kontrolü önerilir.")
