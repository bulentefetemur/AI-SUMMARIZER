# AI Text Summarizer

This is a personal project created to develop my skills in integrating modern AI APIs (OpenAI) with a practical, dynamic web interface (Flask).

The application takes long text inputs provided by the user, processes them via the OpenAI GPT-3.5 API, and presents a short 2-3 sentence summary of the text.

## Key Features

- **AI Integration:** Leverages the OpenAI API (GPT-3.5) for text summarization. The AI is prompted to respond in the **same language** as the input text (e.g., TR input gets TR summary, EN input gets EN summary).
- **Dynamic Frontend:**
  - **Theme Toggle:** A user-clickable button to switch between Light and Dark modes.
  - **System Theme Detection:** Automatically selects the theme (Light/Dark) based on the user's OS preference (`prefers-color-scheme`) on initial load.
  - **Multilingual UI (EN/TR):** Automatically detects the user's browser language (`navigator.language`) and displays all UI elements (buttons, titles, placeholders) in either Turkish or English.
- **Backend Processing:** Uses Python (Flask) to handle incoming requests from the frontend and securely manage API calls.
- **Secure Key Management:** Uses `.env` and `python-dotenv` to keep API keys secure and out of the version control (Git) repository.

## Technologies Used

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS (Variables), JavaScript (DOM)
- **API:** OpenAI
- **Security:** python-dotenv

## Installation and Running

1.  Clone this repository to your computer:
    ```bash
    git clone [YOUR_REPO_URL_HERE]
    ```
2.  Navigate to the project directory:
    ```bash
    cd AI-SUMMARIZER
    ```
3.  Install the required libraries:
    ```bash
    pip install -r requirements.txt
    ```
4.  Create a `.env` file in the project's root directory and add the following content (Enter your own key):
    ```
    OPENAI_API_KEY="sk-..."
    ```
5.  Run the application:
    ```bash
    python app.py
    ```
6.  Open `http://127.0.0.1:5000/` in your browser.

---

# AI Metin Özetleyici

Bu proje, modern yapay zeka API'lerini (OpenAI) pratik ve dinamik bir web arayüzüyle (Flask) entegre etme becerilerimi geliştirmek amacıyla oluşturulmuş kişisel bir çalışmadır.

Uygulama, kullanıcı tarafından sağlanan uzun metin girdilerini alır, OpenAI GPT-3.5 API'si aracılığıyla işler ve metnin 2-3 cümlelik kısa bir özetini sunar.

## Temel Özellikler

- **Yapay Zeka Entegrasyonu:** Metin özetleme işlemleri için OpenAI API'si (GPT-3.5) kullanır. Yapay zeka, girilen metinle **aynı dilde** yanıt verecek şekilde (örn: TR metne TR özet, EN metne EN özet) yönlendirilmiştir.
- **Dinamik Arayüz (Frontend):**
  - **Tema Değiştirici:** Aydınlık ve Karanlık modlar arasında geçiş yapmak için kullanıcı tarafından tıklanabilir bir buton.
  - **Sistem Teması Algılama:** Sayfa ilk yüklendiğinde, kullanıcının işletim sistemi tercihine (`prefers-color-scheme`) göre temayı (Aydınlık/Karanlık) otomatik olarak seçer.
  - **Çok Dilli Arayüz (TR/EN):** Kullanıcının tarayıcı dilini (`navigator.language`) otomatik olarak algılar ve tüm arayüz elemanlarını (butonlar, başlıklar, yer tutucular) Türkçe veya İngilizce olarak gösterir.
- **Backend İşlemleri:** Arayüzden gelen istekleri işlemek ve API çağrılarını güvenli bir şekilde yönetmek için Python (Flask) kullanır.
- **Güvenli Anahtar Yönetimi:** API anahtarlarını güvende tutmak ve sürüm kontrol (Git) sistemine dahil etmemek için `.env` ve `python-dotenv` kullanımı.

## Kullanılan Teknolojiler

- **Backend:** Python, Flask
- **Frontend:** HTML, CSS (Değişkenler), JavaScript (DOM)
- **API:** OpenAI
- **Güvenlik:** python-dotenv

## Kurulum ve Çalıştırma

1.  Bu repoyu bilgisayarınıza klonlayın:
    ```bash
    git clone [REPO_URL'Sİ_BURAYA_GELECEK]
    ```
2.  Proje dizinine gidin:
    ```bash
    cd AI-SUMMARIZER
    ```
3.  Gerekli kütüphaneleri yükleyin:
    ```bash
    pip install -r requirements.txt
    ```
4.  Proje ana dizininde bir `.env` dosyası oluşturun ve şu içeriği ekleyin (Kendi anahtarınızı girin):
    ```
    OPENAI_API_KEY="sk-..."
    ```
5.  Uygulamayı çalıştırın:
    ```bash
    python app.py
    ```
6.  Tarayıcınızda `http://127.0.0.1:5000/` adresini açın.
