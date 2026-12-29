from flask import Flask

app = Flask(__name__)

def add(a, b):
    return a + b

def is_even(n):
    return n % 2 == 0

@app.route("/")
def home():
    return "Hello, CI/CD is working!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
