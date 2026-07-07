from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return """
    <h1>WD3 Assignment 3 Flask API</h1>

    <p>Flask app with 3 routes:</p>

    <ul>
        <li><strong>GET /</strong> - Shows user instructions</li>
        <li><strong>POST /convert</strong> - Converts an image using Pillow</li>
        <li><strong>POST /emojize</strong> - Converts emoji text to using the emoji package</li>
    </ul>
    """

if __name__ == "__main__":
    app.run(debug=True)