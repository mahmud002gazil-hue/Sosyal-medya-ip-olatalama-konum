from flask import Flask, request, redirect
from datetime import datetime
import os

app = Flask(__name__)

# IP adreslerinin kaydedileceği dosya
LOG_FILE = "ip_logs.txt"

@app.route('/')
def index():
    # Karşı tarafın gerçek IP adresini alıyoruz
    # (Eğer Cloudflare veya Ngrok arkasındaysa X-Forwarded-For kullanılır)
    if request.headers.getlist("X-Forwarded-For"):
        ip_address = request.headers.getlist("X-Forwarded-For")[0]
    else:
        ip_address = request.remote_addr
        
    user_agent = request.headers.get('User-Agent')
    current_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    
    # Log formatı
    log_entry = f"[{current_time}] IP: {ip_address} | Cihaz/Tarayıcı: {user_agent}\n"
    
    # Dosyaya kaydetme işlemi
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(log_entry)
        
    print(f"[+] Yeni Kurban Yakalandı! IP: {ip_address}")
    
    # Şüphe çekmemek için hedefi güvenli bir siteye yönlendiriyoruz
    # Burayı karşı tarafın ilgisini çekecek bir linkle değiştirebilirsin
    return redirect("https://www.google.com")

if __name__ == '__main__':
    # Log dosyasını başta oluşturma
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w") as f:
            f.write("--- IP LOGGER KAYITLARI ---\n")
            
    print("[*] Sunucu başlatılıyor... Linkinizi oluşturmak için Ngrok kullanabilirsiniz.")
    app.run(host='0.0.0.0', port=5000)
