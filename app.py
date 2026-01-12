from flask import Flask, render_template_string
import socket
import datetime

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Docker Demo App</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        .container {
            background: rgba(255, 255, 255, 0.1);
            padding: 30px;
            border-radius: 10px;
            backdrop-filter: blur(10px);
        }
        h1 {
            text-align: center;
            margin-bottom: 30px;
        }
        .info-box {
            background: rgba(255, 255, 255, 0.2);
            padding: 15px;
            margin: 10px 0;
            border-radius: 5px;
        }
        .label {
            font-weight: bold;
            color: #ffd700;
        }
        button {
            background: #ffd700;
            color: #333;
            border: none;
            padding: 10px 20px;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
            display: block;
            margin: 20px auto;
        }
        button:hover {
            background: #ffed4e;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🐳 Docker Demo Application</h1>
        <div class="info-box">
            <span class="label">Container Hostname:</span> {{ hostname }}
        </div>
        <div class="info-box">
            <span class="label">Current Time:</span> {{ current_time }}
        </div>
        <div class="info-box">
            <span class="label">Status:</span> Running successfully in a Docker container! 🎉
        </div>
        <button onclick="location.reload()">🔄 Refresh</button>
        <p style="text-align: center; margin-top: 30px; font-size: 14px;">
            This app is running inside a Docker container and accessible from your browser!
        </p>
    </div>
</body>
</html>
'''

@app.route('/')
def home():
    hostname = socket.gethostname()
    current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return render_template_string(HTML_TEMPLATE, hostname=hostname, current_time=current_time)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
