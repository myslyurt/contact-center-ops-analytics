<p align="center">
  <a href="https://contact-center-ops.streamlit.app" target="_blank"><img src="https://img.shields.io/badge/Canl%C4%B1_Demo-Streamlit_Panelini_A%C3%A7-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Canlı Demo"></a>
</p>

<div align="center">

<img src="reports/figures/readme_header_banner.png" alt="Çağrı Merkezi Operasyon ve QA Zekâsı Başlık Görseli" width="100%" />

# Çağrı Merkezi Operasyon & QA Zekâsı (`85.907` Etkileşim)

### Uçtan Uca BPO Supervisor Analitiği, Six Sigma Teşhisleri, QA NLP Önceliklendirme, Adil Case-Mix Karneleri ve Canlı 90 Günlük Etki Simülatörü

<p>
<img src="https://img.shields.io/badge/PYTHON-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
<img src="https://img.shields.io/badge/LIGHTGBM%20%2B%20ENSEMBLE-ML%20PIPELINE-5B1A78?style=for-the-badge&logo=scikitlearn&logoColor=white" alt="ML Pipeline" />
<img src="https://img.shields.io/badge/SHAP-A%C3%87IKLANAB%C4%B0L%C4%B0RL%C4%B0K-C10C79?style=for-the-badge" alt="SHAP" />
<img src="https://img.shields.io/badge/NLP-VADER%20%2B%20TF--IDF-00A878?style=for-the-badge" alt="NLP" />
<img src="https://img.shields.io/badge/SIX%20SIGMA-SPC%20%26%20PARETO-2D0B42?style=for-the-badge" alt="Six Sigma" />
</p>

<p>
<img src="https://img.shields.io/badge/STREAMLIT-%C4%B0NTERAKT%C4%B0F%20PANEL-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
<img src="https://img.shields.io/badge/PLOTLY-Y%C3%96NET%C4%B0C%C4%B0%20GRAF%C4%B0KLER%C4%B0-3F4F75?style=for-the-badge&logo=plotly&logoColor=white" alt="Plotly" />
<img src="https://img.shields.io/badge/DURUM-PORTF%C3%96YE%20HAZIR-00A878?style=for-the-badge" alt="Durum" />
<img src="https://img.shields.io/badge/L%C4%B0SANS-MIT-6B677A?style=for-the-badge" alt="Lisans" />
</p>

<p>
<a href="https://www.linkedin.com/in/YOUR-LINKEDIN-HANDLE">
<img src="https://img.shields.io/badge/LinkedIn-Murat%20Ye%C5%9Filyurt-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
</a>
<a href="https://contact-center-ops.streamlit.app">
<img src="https://img.shields.io/badge/Canl%C4%B1%20Panel-Streamlit%20Komuta%20Merkezi-C10C79?style=for-the-badge&logo=streamlit&logoColor=white" alt="Dashboard" />
</a>
<a href="reports/executive_presentation.pdf">
<img src="https://img.shields.io/badge/Y%C3%B6netici%20Sunumu-G%C3%B6r%C3%BCnt%C3%BCle%20%2F%20%C4%B0ndir-5B1A78?style=for-the-badge&logo=adobeacrobatreader&logoColor=white" alt="Sunum" />
</a>
</p>

**🇹🇷 Türkçe (`README.tr.md`)**  |  **🇬🇧 [Read in English (README.md)](https://www.google.com/search?q=README.md)**  |  **📓 [Tam Analiz Notebook'u (notebooks/bpo_agent_performance_analysis.ipynb)](https://www.google.com/search?q=notebooks%2Fbpo_agent_performance_analysis.ipynb)**

</div>

## Yönetici Özeti

Çoğu çağrı merkezi raporu yalnızca betimsel ortalamalarda durur ("CSAT %82"). Oysa bir **Operasyon Supervisor'ı veya Kalite Güvence (QA) Lideri** tek başına ortalamayla ekip yönetemez; hataların *neden* çıktığını, zorlu kuyruklar yüzünden *kimin* haksız puanlandığını, QA ekibinin *önce hangi kayıtları* denetlemesi gerektiğini ve 90 günlük bir aksiyon planının *ayda kaç şikayeti önleyeceğini* bilmek zorundadır.

Bu proje, **`85.907` e-ticaret müşteri destek etkileşimini** (`1.371` temsilci, `40` supervisor, `6` yönetici, `57` alt kategori) **2026 küresel çağrı merkezi KPI planlama bantlarıyla** kıyaslayarak **Six Sigma DMAIC teşhislerinden açıklanabilir makine öğrenmesine, adil case-mix karnelerine, koçluk personalarına ve canlı Streamlit simülatörüne** kadar uçtan uca bir karar mekanizması kurar.

| Operasyonel Sütun | Mevcut Durum | 2026 Sektör Çıpası | Proje Çıktısı / Ölçülen Kazanım | 
| ----- | ----- | ----- | ----- | 
| **Top-2 Box CSAT** | `%82.46` | `%88.00` (Taban: `%80`) | 90 günlük ardışık planla **`%85.73` (+3.27 puan)** öngörüsü | 
| **DSAT Hata Oranı & Sigma** | `%14.57` (`2.56σ` / `145.658 DPMO`) | `3.00σ` (`66.807 DPMO`) | **`2.70σ`** seviyesi (aylık **`~2.812` DSAT önleme**) | 
| **SLA ≤15dk Uyumu** | `%65.68` (Medyan FRT: `6.0dk`) | `%82.00` (Taban: `%75`) | **15 Dk SLA Uçurumu** (`<=2dk: %89.48` vs. `>24sa: %59.85`) | 
| **QA Hata Yakalama Verimi** | Rastgele Örnekleme ile `%20.0` | Risk Sıralı QA | %20 denetim bütçesiyle **`%55.01` DSAT yakalama (`2.75×` Lift)** | 
| **Supervisor Adalet Skoru** | Ham CSAT Sıralaması | Kuyruk Zorluğu Düzeltmeli | **OOF Fair Delta** Gizli Yıldızları çıkardı (`#19 → #2`, `+2.39p`) | 
| **Temsilci Koçluk Hassasiyeti** | Genel Saha Koçluğu | Persona Tabanlı | **4 K-Means Personası** `163` öncelikli temsilciyi ayırdı (`-6.91p`) | 

## Yanıtlanan 6 Temel Operasyon & QA Sorusu

| \# | İş / Operasyon Sorusu | Uygulanan Yöntem | Doğrulanmış Bulgu ve Saha Aksiyonu | 
| ----- | ----- | ----- | ----- | 
| **1** | **2026 sektör standartlarının neresindeyiz, en büyük kayıp nerede?** | Fact + Referans Bant Eşleşmesi, Six Sigma DPMO, 80/20 Pareto | **Email** en zayıf kanal (`2.23σ` / `231.558 DPMO`). 57 alt kategoriden yalnızca **4'ü (`%7.0`) tüm DSAT'ların `%56.08`'ini** üretiyor (*Reverse Pickup Enquiry*, *Delayed*, *Order status enquiry*, *Installation/demo*). | 
| **2** | **Ağustos sonundaki DSAT düşüşü bir hız başarısı mıydı?** | Günlük `±3σ` SPC p-Chart & Rejim Kayması RCA | **Hayır — Simpson Paradoksu (Case-Mix Kayması).** Siparişe bağlı zorlu talepler `-12.04 puan` (`%25.80 → %13.76`, `p < 0.0001`) ve VIP (`>5k`) yarıya düştü; medyan FRT farkı istatistiksel olarak anlamsızdı (`6.0dk` vs `5.0dk`, `p = 0.2071`). | 
| **3** | **Şikayetlerin ne kadarı Temsilci hatası, ne kadarı Süreç/Politika?** | VADER Duygu Analizi (`28.742` yorum) + Ayrık Sahiplik Taksonomisi | Nedeni belli DSAT yorumlarının **`%72.6`'sı süreç/politika/tedarikçi** kaynaklı. Temsilci kaynaklı vakalar (*Agent Conduct* `%16.8` CSAT; *Unresolved FCR* `%21.9` CSAT) hacimce küçük ama şiddetçe yıkıcı. `796` Gizli Memnuniyetsizlik ve `759` Kibar DSAT yakalandı. | 
| **4** | **Anket gelmeden DSAT riskini tahmin edip QA'yı önceliklendirebilir miyiz?** | Sızıntısız LightGBM Ablation, 5-Fold Stratified CV Ensemble, SHAP | Feature Engineering ile ROC-AUC **`0.658` → `0.718` → `+NLP 0.798`** seviyesine çıktı. 5-Fold CV Şampiyonu (`Soft-Voting Ensemble`: `0.7086 ± 0.0067 AUC`, Brier `0.1136`) %20 QA bütçesiyle **`2.75×` Lift** sağladı (`%10` bütçede `3.76×`). | 
| **5** | **Supervisor ve Temsilcileri ham CSAT ile yargılamak adil mi?** | Tam `85.907` satır OOF Beklenen DSAT + K-Means (`k = 4`, `n = 799`) | Ham sıralama zorlu kuyruğa bakan ekipleri cezalandırır. **Fair Delta (`Beklenen − Gerçek DSAT`)** ile `Abigail Suzuki` `#19 → #2` (`+2.39p`) yükselirken gerçek koçluk öncelikleri (`Oliver Nguyen -16.03`, `Zoe Yamamoto -4.02`, `Emma Park -3.30`) netleşti. | 
| **6** | **90 günde çift sayım olmadan en yüksek ROI'yi hangi paket verir?** | Ardışık Counterfactual What-If Simülasyonu + Uyum Hassasiyeti | **VIP ≤5dk** (`+0.43p`), **Email Fix** (`+0.19p`), **Trainee Re-Route** (`+0.62p`), **15dk SLA Cap** (`+1.52p`) ve **Cohort-4 Koçluğu** (`+0.51p`) birleşimi CSAT'ı **`%82.46 → %85.73`** bandına taşıyor (`2.55σ → 2.70σ`, `-2.812 DSAT/ay`). | 

## Sıfırdan Başlayanlar İçin Metrik Rehberi (Adım Adım Anlatım)

Bu projeyi teknik olmayan bir gözle (İK, iş birimi veya yeni başlayan veri analisti) inceliyorsanız, rapordaki tüm temel kavramların en sade hali ve hesaplama mantığı şöyledir:

<details open>
<summary><strong>Adım adım metrik tanımlarını ve formülleri aç / kapat</strong></summary>

1. **Top-2 Box CSAT (%) — Müşteri Memnuniyeti**

   * *Sade anlatım:* 1 ile 5 arasında puan veren her 100 müşteriden kaçı **4 veya 5** verdi?

   * *Formül:* `CSAT % = (4 veya 5 Puan Sayısı / Toplam Etkileşim) × 100` → **`%82.46`**

2. **DSAT (%) — Müşteri Memnuniyetsizliği (Hata Oranı)**

   * *Sade anlatım:* Her 100 müşteriden kaçı **1 veya 2** verdi? Six Sigma kalite mühendisliğinde her DSAT kaydı bir **süreç hatası (defect)** sayılır.

   * *Formül:* `DSAT % = (1 veya 2 Puan Sayısı / Toplam Etkileşim) × 100` → **`%14.57`** (`12.513` hata)

3. **FRT ve 15 Dakikalık SLA Uçurumu — İlk Yanıt Süresi**

   * *Sade anlatım:* Müşteri sorunu bildirdikten kaç dakika sonra temsilci yanıt verdi? Verimiz, **15 dakikayı geçince** memnuniyetin keskin biçimde çöktüğünü gösteriyor (`<=2dk: %89.48` → `16–60dk: %76.08` → `>24sa: %59.85`).

   * *Veri Hijyeni:* Negatif yanıt süresine sahip `3.128` kayıt (sistem saat/log hatası) sessizce silinmek yerine bayraklanıp ayrıca raporlandı.

4. **DPMO ve Six Sigma Seviyesi (`σ`)**

   * *Sade anlatım:* **1.000.000 etkileşim** yönetseydik kaçında müşteri memnuniyetsiz ayrılırdı? Hata oranını evrensel Sigma skoruna çevirmek kanalları tek bir ölçekte kıyaslamamızı sağlar.

   * *Formül:* `DPMO = DSAT Oranı × 1.000.000` · `Sigma = Φ⁻¹(1 − DSAT Oranı) + 1.5` (standart 1.5σ uzun vadeli kayma) → **`145.658 DPMO` = `2.56σ`**

5. **SPC p-Chart (`±3σ` Kontrol Limitleri)**

   * *Sade anlatım:* Günlük DSAT doğal olarak iner çıkar. SPC grafiği üst (`UCL`) ve alt (`LCL`) istatistiksel sınırlar çizerek yöneticinin günlük gürültüye değil, **gerçek anomalilere (özel nedenlere)** odaklanmasını sağlar.

   * *Formül:* `UCL / LCL = p̄ ± 3 × √(p̄(1 − p̄) / n_gün)`

6. **Fair Delta (Kuyruk Zorluğuna Göre Düzeltilmiş Adil Performans)**

   * *Sade anlatım:* Basit şifre sıfırlayan temsilcinin CSAT'ı, gecikmiş VIP iade krizini çözen temsilciden doğal olarak yüksek çıkar. 5-Fold Out-of-Fold ML modelimiz her kaydın kuyruk zorluğuna göre **Beklenen DSAT** olasılığını hesaplar.

   * *Formül:* `Fair Delta = Beklenen DSAT % − Gerçekleşen DSAT %`

   * *Yorum:* **Pozitif (`+`)** skor, zorlu kuyrukta beklenenden iyi performansı (*Gizli Yıldız*); **Negatif (`−`)** skor ise zorluk düzeltmesine rağmen gerçek koçluk ihtiyacını gösterir.

7. **Risk Sıralı QA Lift (`2.75×`)**

   * *Sade anlatım:* QA ekibi tüm çağrıların %100'ünü dinleyemez. Rastgele `%20` kayıt dinlenirse hataların `%20`'si yakalanır. Modelimizin en riskli bulduğu `%20` dinlendiğinde tüm DSAT'ların **`%55.01`'i** yakalanır (`55.01 / 20.0 = 2.75×` verimlilik artışı).

</details>

## Görsel Vitrin & Temel Bulgular

### 1. 15 Dakikalık SLA Uçurumu ve Alan Özellik Mühendisliği

İlk yanıt süresi `<=5dk` içinde tutulduğunda CSAT `%88–%89.5` (2026 çıpası) bandında kalırken, 15 dakika aşıldığında `%76.08`'e ve 24 saat sonrasında `%59.85`'e sert düşüş yaşanıyor.

<img src="reports/figures/09_feature_engineering_and_decay_dashboard.png" alt="15 Dakika SLA Uçurumu" width="100%" />

### 2. Six Sigma Tabanı (`[Measure]`) ve SPC Rejim Kayması Kök Neden Analizi (`[Analyze]`)

**Email** kanalı **`2.23σ` (`231.558 DPMO`)** ile en zayıf halkadır. Ağustos sonundaki (`24–30 Ağustos`) DSAT düşüşünün hız mucizesi değil, zorlu sipariş kayıtlarındaki `-12.04 puan` azalmadan doğan **Simpson Paradoksu** olduğu kanıtlanmıştır.

<img src="reports/figures/10_six_sigma_baseline_dashboard.png" alt="Six Sigma Taban Analizi" width="100%" />
<img src="reports/figures/11_spc_regime_shift_rca.png" alt="SPC Rejim Kayması Kök Neden Analizi" width="100%" />

### 3. QA Metin Analitiği: Temsilci Kaynaklı vs. Süreç/Politika Sahipliği

`28.742` müşteri yorumunun VADER ve operasyonel taksonomi ile ayrıştırılması, nedeni belli DSAT'ların **`%72.6`'sının süreç/politika/tedarikçi** kaynaklı olduğunu ortaya koyarak haksız temsilci cezalandırmalarının önüne geçer.

<img src="reports/figures/13_qa_rootcause_escalation_matrix.png" alt="QA Kök Neden ve Sahiplik Matrisi" width="100%" />

### 4. Sızıntısız ML Ablation, 5-Fold CV Şampiyonu ve SHAP Açıklanabilirliği

3 aşamalı ablation deneyi her veri katmanının net katkısını ölçtü (`Ham CRM 0.658` → `+ Ops FE 0.718` → `+ NLP VoC 0.798 AUC`). SHAP grafikleri model kararlarını doğrudan saha kurallarına dönüştürür (`frt_minutes`, `Return request`, `item_price`, `Morning shift`).

<img src="reports/figures/14_ml_benchmark_and_fe_ablation.png" alt="ML Benchmark ve Feature Engineering Ablation" width="100%" />
<img src="reports/figures/17_shap_global_and_local_explainability.png" alt="SHAP Global ve Lokal Açıklanabilirlik" width="100%" />

### 5. Adil Case-Mix Karneleri, QA Lift Eğrisi ve K-Means Koçluk Personalaları

OOF Beklenen DSAT ve K-Means (`k = 4`, `n = 799` temsilci `>=50` kayıt, 2D PCA `%76.4` varyans) birleşimi, yöneticilere hem **adil ekip sıralaması** hem de **4 hedefli koçluk reçetesi** sunar (`Cohort-4`: `163` temsilci, `%72.53` CSAT, `-6.91 puan` Fair Delta).

<img src="reports/figures/18_fair_scorecards_and_qa_lift.png" alt="Adil Karneler ve QA Lift" width="100%" />
<img src="reports/figures/19_kmeans_agent_coaching_personas.png" alt="K-Means Temsilci Koçluk Personalaları" width="100%" />

### 6. Yönetici 90 Günlük Etki Simülasyonu (Efor vs. ROI ve CSAT Köprüsü)

Sıfır çift sayımlı ardışık simülasyon ve `%25–%100` gerçek saha uyum eğrileriyle 90 günlük iyileşme rotası **`%82.46 (2.55σ)` → `%85.73 (2.70σ)`** ve aylık **`~2.812` önlenen DSAT** olarak modellenmiştir.

<img src="reports/figures/20_whatif_operational_impact_simulation.png" alt="90 Günlük Etki Simülasyonu" width="100%" />

## İnteraktif Streamlit Komuta Merkezi

Proje, canlı yönetici demoları ve saha simülasyonları için 5 sekmeli bir **Streamlit Supervisor & QA Komuta Merkezi** (`dashboard/app.py`) içerir:

1. **Executive & Six Sigma Pulse:** 2026 çıpalarına karşı canlı KPI kartları, 15 dk SLA Uçurumu, 80/20 Pareto, Kanal Sigma ve Günlük `±3σ` SPC p-Chart.

2. **Canlı 90 Günlük Simülatör (Soluk Önce vs. Canlı Sonra):** 10 canlı kontrol (Supervisor seçimi, VIP Fast-Track, Email → Callback, Trainee Re-Route, SLA Cap, Sabah Vardiyası WFM Dengeleme, Self-Servis Bot, Saha Uyumu, Cohort-4 Koçluğu ve QA Bütçesi).

3. **Adil Karneler & Koçluk Personalaları:** Supervisor Fair Delta tablosu, 2D PCA Persona haritası ve Z-skor KPI ısı haritası.

4. **QA NLP & Kök Neden Sahipliği:** VADER duygu bantları, Gizli Memnuniyetsizlik / Kibar DSAT sayaçları ve sahiplik dağılımı.

5. **Canlı Tekil Ticket DSAT Risk Göstergesi:** Herhangi bir canlı talebin özelliklerini seçip anlık DSAT risk olasılığını (`%0–%100`) ve önerilen Supervisor/QA aksiyon planını üretir.

## Dürüst Metodolojik Sınırlar ve Varsayımlar

1. **AHT Eksikliği (`%99.72` eksik, `n = 242` kayıtlı çağrı):** `240–480sn` tatlı nokta bulgusu (`%93.14` vs. `%79.55` CSAT, Fisher `p = 0.0193`) kayıtlı çağrılarda anlamlıdır ancak tam telefon logu olmadan tüm filoya genellenemez.

2. **FCR Vekil (Proxy) Metrik:** Veri setinde 7 günlük tekrar aramayı takip edecek kalıcı `customer_id` bulunmadığından FCR proxy kullanılmıştır; canlı ortamda CRM müşteri kimliğiyle doğrulanmalıdır.

3. **Sürekli Temsilci Spektrumu (`k = 4`, Silhouette `= 0.1964`):** Temsilci performansı keskin duvarlarla ayrılan adalar değil sürekli bir spektrumdur; K-Means kümeleri **operasyonel koçluk katmanları** olarak konumlandırılmalıdır.

4. **Counterfactual Simülasyon vs. Canlı A/B Testi:** 90 günlük simülasyon model koşullu olasılıklarına dayanır; canlı sahada `%100` yerine **`%50–%75` uyum bandı** (`1.202`–`1.788` ops-only DSAT/ay) hedef alınmalıdır.

## Klasör Yapısı ve Hızlı Başlangıç

```
bpo-agent-performance-qa/
├── .streamlit/
│   └── config.toml                          # Kurumsal mor-magenta SaaS teması
├── dashboard/
│   └── app.py                               # 5 sekmeli Streamlit Komuta Merkezi
├── data/
│   ├── raw/                                 # Flipkart Destek (85.907x20) + 2026 KPI Bantları (54x6)
│   └── processed/                           # Temizlenmiş, FE ve NLP zenginleştirilmiş Parquet dosyaları
├── models/
│   ├── lgbm_operational_presurvey.joblib    # Anket öncesi operasyonel DSAT modeli
│   └── lgbm_qa_triage_nlp.joblib            # Etkileşim sonrası QA + NLP modeli
├── notebooks/
│   └── bpo_agent_performance_analysis.ipynb # 7 aşamalı tam notebook + canlı ipywidgets simülatörü
├── reports/
│   └── figures/                             # 20 yönetici grafiği + başlık görseli
├── README.md                                # İngilizce dokümantasyon
├── README.tr.md                             # Türkçe dokümantasyon
└── requirements.txt                         # Python bağımlılıkları


```

### Yerelde Çalıştırma

```
# 1. Depoyu klonla
git clone https://github.com/YOUR-GITHUB-HANDLE/bpo-agent-performance-qa.git
cd bpo-agent-performance-qa

# 2. Sanal ortam oluştur ve bağımlılıkları kur
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 3. İnteraktif Supervisor & QA Komuta Merkezini başlat
streamlit run dashboard/app.py


```

### Veri Kaynakları

* **E-Ticaret Müşteri Destek Verisi (`85.907 × 20`):** [Kaggle — Customer Support Data](https://www.google.com/search?q=https%3A%2F%2Fwww.kaggle.com%2Fdatasets%2Fakashbommidi%2Fcustomer-support-data)

* **2026 Çağrı Merkezi KPI Planlama Bantları (`54 × 6`, Referans Tablosu):** [Call Force Global — Call Center KPI Benchmarks](https://www.google.com/search?q=https%3A%2F%2Fcallforce.global%2Ftools%2Fcall-center-kpi-benchmarks%2F)

## Yazar ve İletişim

<div align="center">

**Murat Yeşilyurt**

*Çağrı Merkezi Operasyon Supervisor & Veri Analitiği Uzmanı*

<p>
<a href="https://www.linkedin.com/in/YOUR-LINKEDIN-HANDLE">
<img src="https://img.shields.io/badge/LinkedIn-Ba%C4%9Flant%C4%B1%20Kur-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" />
</a>
<a href="https://github.com/YOUR-GITHUB-HANDLE">
<img src="https://img.shields.io/badge/GitHub-Portf%C3%B6y-1F1D2B?style=for-the-badge&logo=github&logoColor=white" alt="GitHub" />
</a>
</p>

*Bu operasyonel analitik rehberini faydalı bulduysanız depoya yıldız (⭐) bırakabilirsiniz!*

</div>