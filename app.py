from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Containerized DevOps App</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #4facfe, #00f2fe);
                text-align: center;
                color: white;
                margin-top: 150px;
            }

            .box {
                background: rgba(0,0,0,0.3);
                padding: 40px;
                border-radius: 10px;
                display: inline-block;
            }

            h1 {
                font-size: 40px;
            }

            p {
                font-size: 20px;
            }
        </style>
    </head>
    <body>
        <div class="box">
            <h1>🚀 DevOps Containerized Web App</h1>
            <p>Application successfully running inside a Docker Container.</p>
            <p>Deployed using Docker.</p>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)