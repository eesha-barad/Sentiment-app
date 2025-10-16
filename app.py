from flask import Flask, request, render_template_string
from transformers import pipeline

app = Flask(__name__)
sentiment_pipeline = pipeline("sentiment-analysis")

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
<title>Sentiment Analyzer</title>
<style>
body { font-family: Arial; text-align: center; margin-top: 50px; }
input[type=text] { width: 60%; padding: 10px; }
button { padding: 10px 20px; margin-top: 10px; }
</style>
</head>
<body>
<h2>😊 Sentiment Analyzer 😊</h2>
<form method="POST">
<input type="text" name="text" placeholder="Enter your text" required>
<br>
<button type="submit">Analyze</button>
</form>
{% if result %}
<h3>Result: {{ result }}</h3>
{% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    if request.method == "POST":
        text = request.form["text"]
        result = sentiment_pipeline(text)[0]["label"]
    return render_template_string(HTML_TEMPLATE, result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
