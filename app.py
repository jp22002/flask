from flask import Flask

app = flask(__name__)

@app.route('/')
def home():
    #Homepage :yayay:
    return "Hello World!"

if __name__ = "__main__":
    app.run(debug=True)