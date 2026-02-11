from flask import Flask, jsonify
from flask_cors import CORS
import sys
import time

app = Flask(__name__)
CORS(app)

# قاعدة بيانات مؤقتة لتخزين وقت آخر ضغطة
status = {"last_click_time": 0}

@app.route('/')
def home():
    return "Mesh Sync Server is Running 🚀"

@app.route('/trigger')
def trigger():
    # تسجيل وقت الضغطة الحالية بالملي ثانية
    status["last_click_time"] = int(time.time() * 1000)
    print(f"⚡ [ACTION]: تم الضغط من أحد الجوالات عند: {status['last_click_time']}", file=sys.stderr)
    return jsonify({"status": "signal_sent", "timestamp": status["last_click_time"]})

@app.route('/check')
def check():
    return jsonify({"last_click_time": status["last_click_time"]})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000)