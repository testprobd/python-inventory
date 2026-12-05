# Inventory API
Requires Python 3.11+ and Linux/macOS (Gunicorn runs on Unix).
```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
 gunicorn --bind 127.0.0.1:8000 app:app
```
Visit http://localhost:8000 and /health. Stop with Ctrl+C. APP_NAME is optional. To test direct access on EC2 temporarily bind to 0.0.0.0:8000 and restrict inbound access to your IP. For Nginx use the loopback bind. Run as an unprivileged user under systemd for persistence. Never commit .venv or credentials.
