from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import requests
import os

app = Flask(__name__, static_folder='static')
CORS(app, resources={r"/api/*": {"origins": "*"}})

REMOTE_BASE = 'https://sii3.moayman.top/api'
TIMEOUT = 60

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/static/<path:path>')
def static_files(path):
    return send_from_directory('static', path)

@app.route('/api/text-to-video')
def text_to_video():
    text = request.args.get('text', '').strip()
    if not text:
        return jsonify({'error':'missing text parameter'}), 400
    try:
        r = requests.get(REMOTE_BASE + '/text-to-video.php', params={'text':text}, timeout=TIMEOUT)
        r.raise_for_status()
        return jsonify(r.json())
    except Exception as e:
        return jsonify({'error':str(e)}), 502

@app.route('/api/img-to-video')
def img_to_video():
    link = request.args.get('link', '').strip()
    text = request.args.get('text', '').strip()
    if not link:
        return jsonify({'error':'missing link parameter'}), 400
    try:
        params = {'link': link}
        if text:
            params['text'] = text
        r = requests.get(REMOTE_BASE + '/img-to-video.php', params=params, timeout=TIMEOUT)
        r.raise_for_status()
        return jsonify(r.json())
    except Exception as e:
        return jsonify({'error':str(e)}), 502

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=True)
