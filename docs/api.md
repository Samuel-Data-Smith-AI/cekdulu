# Kontrak API

## POST /check
Request:
```json
{"type": "text", "content": "..."}
```
`type`: text, image, atau link (image dikirim base64).

Response:
```json
{"check_id": "abc123", "risk": "tinggi", "category": "phishing_akun", "red_flags": ["minta OTP"], "advice": ["Jangan berikan OTP"]}
```
- `risk`: rendah, sedang, tinggi
- `category`: lihat docs/label.md
- `check_id`: dibuat oleh AI service (FastAPI)

## POST /feedback
Request:
```json
{"check_id": "abc123", "correct": false, "note": "..."}
```
