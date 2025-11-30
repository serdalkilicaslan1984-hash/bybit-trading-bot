# TradingView Webhook → Bybit Testnet FastAPI Bot

## Özellikler
- TradingView webhook alert’lerini alır, doğrular, Bybit testnet’e market order gönderir.
- HMAC/secret doğrulama, deduplication, logging.
- Docker ile deploy edilebilir.
- .env ile secret yönetimi.

## Kurulum
1. `.env.example` dosyasını `.env` olarak kopyala ve API anahtarlarını doldur.
2. `docker build -t bybit-bot .`
3. `docker run --env-file .env -p 8000:8000 bybit-bot`
4. TradingView’da webhook URL olarak `http://<VPS_IP>:8000/webhook` gir.

## Test
- TradingView’dan örnek JSON alert gönder.
- Bybit testnet UI’dan pozisyonları kontrol et.

## Güvenlik
- Sadece testnet anahtarları ile başla.
- Secret’ı kimseyle paylaşma.
- VPS ve API key’lerini koru.

## Kaynaklar
- [Bybit API v5](https://bybit-exchange.github.io/docs/v5/order/create-order)
- [TradingView Webhook Alerts](https://www.tradingview.com/support/solutions/43000529348-how-to-configure-webhook-alerts/)
