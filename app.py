from flask import Flask, render_template, request

app = Flask(__name__)

def check_phishing(url):

    suspicious_keywords = [
    "login","verify","update","bank","account","secure",
    "signin","ebayisapi","webscr","paypal","password"
    ]

    score = 0

    if len(url) > 75:
        score += 2

    if "@" in url:
        score += 2

    if "-" in url:
        score += 1

    for word in suspicious_keywords:
        if word in url.lower():
            score += 1

    if score >= 4:
        result = "⚠️ Unsafe: Possible Phishing Website"
    else:
        result = "✅ Safe Website"

    return result, score


@app.route("/", methods=["GET","POST"])
def index():

    result = ""
    score = 0

    if request.method == "POST":
        url = request.form.get("url")
        result, score = check_phishing(url)

    return render_template("index.html", result=result, score=score)


if __name__ == "__main__":
    app.run(debug=True)