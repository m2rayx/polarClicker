from flask import Flask, request

app = Flask(__name__)
clicks = 0

@app.route("/", methods=["GET", "POST"])
def home():
    global clicks

    if request.method == "POST":
        clicks += 1

    return f"""
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Polar Clicker</title>
    </head>
    <body style="background:#111; color:white;
                 text-align:center; font-family:Arial;">

        <h1>🐻‍❄️ POLAR CLICKER</h1>
        <h2>Монеты: {clicks}</h2>

        <form method="POST">
            <button style="font-size:30px; padding:20px;
                           border-radius:20px; cursor:pointer;">
                +1 Монета
            </button>
        </form>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run()