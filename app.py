import os
from flask import Flask
app = Flask(__name__)
@app.get('/')
def index():
    return {'app': os.getenv('APP_NAME', 'Inventory'), 'items': ['keyboard','monitor']}
@app.get('/health')
def health():
    return {'status':'ok'}
