import os
from flask import Flask, request, jsonify, render_template
from openai import OpenAI
from dotenv import load_dotenv

# .env dosyasındaki değişkenleri yükle
load_dotenv()

# Flask uygulamasını başlat
app = Flask(__name__)

# OpenAI istemcisini başlat (API anahtarını .env'den güvenle alır)
client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY")
)

# Ana sayfa isteği geldiğinde (/)
@app.route('/')
def index():
    # templates/index.html dosyasını bul ve kullanıcıya göster
    return render_template('index.html')

# /summarize adresine bir "POST" isteği geldiğinde
@app.route('/summarize', methods=['POST'])
def summarize():
    try:
        # OpenAI API'ına istek at
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": "You are a highly skilled AI assistant. Your task is to summarize the provided text into 2-3 concise sentences. **You must respond in the same language as the provided text.**"
                },
                {
                    "role": "user",
                    "content": f"Summarize this text: \n\n{text_to_summarize}"
                }
            ],
            model="gpt-3.5-turbo", 
        )
        # Gelen cevaptan özeti ayıkla
        summary = chat_completion.choices[0].message.content
        
        # Özeti JSON formatında kullanıcıya geri gönder
        return jsonify({'summary': summary})
    
    except Exception as e:
        # Bir hata olursa, hatayı bildir
        return jsonify({'error': str(e)}), 500

# Bu komut, 'python app.py' çalıştırıldığında web sunucusunu başlatır
if __name__ == '__main__':
    app.run(debug=True)