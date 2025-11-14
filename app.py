import os
from flask import Flask, render_template

app = Flask(__name__)

# Trang chủ
@app.route("/")
def home():
    return render_template("index.html")

# Giới thiệu
@app.route("/about")
def about():
    return render_template("about.html")

# Dịch vụ
@app.route("/services")
def services():
    return render_template("services.html")

# Liên hệ
@app.route("/contact")
def contact():
    return render_template("contact.html")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))  # Lấy port từ Azure
    app.run(host="0.0.0.0", port=port)        # Bind host 0.0.0.0
