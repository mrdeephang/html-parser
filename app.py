from flask import Flask, render_template, request
import requests

app = Flask(__name__)
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; html_parser/1.0)"}

@app.route("/", methods=["GET", "POST"])
def index():
    html = None
    error = None
    url = None
    if request.method == "POST":
        url = request.form.get("url", "").strip()
        if url and not url.startswith("http"):
            url = "https://" + url
        try:
            resp = requests.get(url, headers=HEADERS, timeout=15)
            resp.raise_for_status()
            html = resp.text
        except Exception as e:
            error = f"Error fetching {url}: {e}"
    return render_template("index.html", html=html, error=error, url=url)

@app.route("/health")
def health():
    return {"status": "ok"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)