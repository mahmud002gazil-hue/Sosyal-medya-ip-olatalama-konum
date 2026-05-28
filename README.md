# Sosyal-medya-ip-olatalama-konum
kurulum:

pip install Flask

Projeyi Dış Dünyaya Açma (Ngrok Kullanımı)
​Bu kod lokal bilgisayarında (localhost:5000) çalışır. Instagram'daki birinin bu linke tıklayabilmesi için yerel sunucunu internete açman gerekir. Bunun en kolay yolu Ngrok kullanmaktır.
Ngrok resmi sitesinden ücretsiz bir hesap aç ve bilgisayarına indir.

ngrok http 5000
Ngrok sana https://xxxx-xxxx.ngrok-free.app şeklinde güvenli bir link verecektir. İşte bu linki kopyalayıp Instagram'dan göndermen gerekir.


# Simple Python IP Logger

This is an educational IP logging tool built with Python and Flask. It demonstrates how web servers capture user request headers, including IP addresses and User-Agent strings.

## Features
- Captures real IP address (supports proxy/reverse proxy headers).
- Logs browser and device information.
- Redirects the target to a safe URL to avoid suspicion.
- Saves logs with timestamps.

## Installation & Usage

1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
   cd YOUR_REPO_NAME


pip install -r requirements.txt
python app.py
