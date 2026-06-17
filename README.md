# YDS-Odaklı NLP Kelime Çıkarım ve Tahmin Motoru

YDS, YÖKDİL ve YDT gibi İngilizce akademik sınavlara hazırlık sürecini kolaylaştırmak amacıyla geliştirilmiş asenkron bir Doğal Dil İşleme (NLP) ve Kelime Analiz API'sidir. 

Gönderilen ham İngilizce metinleri analiz ederek, **B2 ve C1** seviyesindeki akademik kelimeleri ayıklar, Türkçe karşılıklarını bulur ve kelimelerin metindeki orijinal bağlam cümlelerini raporlar.

## 🚀 Özellikler
* **Asenkron Mimari:** FastAPI ve `asyncio` altyapısı sayesinde yüksek performans ve düşük yanıt süreleri.
* **Doğal Dil İşleme (NLP):** `spaCy` (`en_core_web_sm`) modeli ile tokenizasyon, lemmatizasyon ve stop-word filtrelemesi.
* **CEFR Seviye Sınıflandırması:** Oxford-5k kelime listesi üzerinden B2/C1 seviyesindeki hedef kelimelerin O(1) zaman karmaşıklığında taranması.
* **Asenkron Paralel Çeviri:** `deep-translator` (Google Translate API) entegrasyonu ile kelimelerin Türkçe karşılıklarının eş zamanlı olarak getirilmesi.
* **Bağlam Çıkarımı:** Hedef kelimenin metin içinde geçtiği orijinal cümlenin otomatik tespiti.
* **Dockerize Tasarım:** Docker ve Docker-Compose desteği ile tek komutla dağıtım ve taşınabilirlik.

---

## 🛠️ Teknolojiler
* **Backend:** Python 3.13, FastAPI, Uvicorn
* **NLP & Çeviri:** spaCy (en_core_web_sm), deep-translator
* **Veritabanı:** Async SQLite (aiosqlite & SQLAlchemy)
* **Dağıtım:** Docker, Docker-Compose, Nginx

---

## 💻 Kurulum ve Çalıştırma

### 1. Yerel Kurulum (Lokal)

Proje klasöründeyken sanal ortam oluşturup bağımlılıkları yükleyin:

```bash
# Sanal ortam oluşturun ve aktif edin
python -m venv venv
venv\Scripts\activate      # Windows için
source venv/bin/activate  # macOS/Linux için

# Bağımlılıkları yükleyin
pip install -r requirements.txt

# spaCy İngilizce modelini indirin
python -m spacy download en_core_web_sm
```

Uygulamayı başlatın:
```bash
uvicorn app.main:app --host 127.0.0.1 --port 8000 --reload
```

---

### 2. Docker ile Çalıştırma

Tüm uygulamayı, Nginx ve veritabanı bağımlılıkları dahil olacak şekilde Docker ile başlatmak için:

```bash
docker compose up --build -d
```

---

## 📡 API Uç Noktaları (Endpoints)

* **Root (Sağlık Kontrolü):** `GET /`
* **Metin Analizi:** `POST /analyze-text`
  * *İstek Gövdesi (Body):*
    ```json
    {
      "text": "The government decided to abolish the outdated law. It was an absolute success."
    }
    ```
  * *Dönen Yanıt (Response):*
    ```json
    [
      {
        "kelime": "abolish",
        "turkce": "ortadan kaldırmak",
        "seviye": "C1",
        "baglam": "The government decided to abolish the outdated law."
      },
      {
        "kelime": "absolute",
        "turkce": "mutlak",
        "seviye": "B2",
        "baglam": "It was an absolute success."
      }
    ]
    ```

### Dokümantasyon Sayfaları
Uygulama çalışırken aşağıdaki adreslerden interaktif dokümantasyona erişebilirsiniz:
* **Swagger UI:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)
