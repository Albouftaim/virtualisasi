from flask import Flask, jsonify
import redis
import os

app = Flask(__name__)

redis_client = redis.Redis(
    host=os.getenv('REDIS_HOST', 'redis'),
    port=int(os.getenv('REDIS_PORT', 6379)),
    decode_responses=True
)

@app.route('/')
def index():
    visit_count = redis_client.incr('visit_count')
    return f"""
    <!DOCTYPE html>
    <html lang="id">
    <head>
        <meta charset="UTF-8">
        <title>Docker Flask + Redis</title>
        <style>
            body {{ font-family: Arial, sans-serif; display: flex; justify-content: center;
                   align-items: center; min-height: 100vh; margin: 0;
                   background: linear-gradient(135deg, #0f2027, #203a43, #2c5364); color: white; }}
            .card {{ text-align: center; background: rgba(255,255,255,0.1); padding: 40px 60px;
                    border-radius: 16px; box-shadow: 0 8px 32px rgba(0,0,0,0.3); }}
            .counter {{ font-size: 72px; font-weight: bold; color: #00d4ff; margin: 20px 0; }}
        </style>
    </head>
    <body>
        <div class="card">
            <div style="font-size:48px">🐳</div>
            <h1>Halo dari Docker Container!</h1>
            <p>Flask + Redis + Nginx</p>
            <div class="counter">{visit_count}</div>
            <p>Total Kunjungan — refresh untuk menambah!</p>
        </div>
    </body>
    </html>
    """

@app.route('/health')
def health():
    try:
        redis_client.ping()
        return jsonify({"status": "healthy", "redis": "connected"}), 200
    except Exception as e:
        return jsonify({"status": "unhealthy", "error": str(e)}), 500

@app.route('/api/count')
def api_count():
    count = redis_client.get('visit_count') or 0
    return jsonify({"visit_count": int(count)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
