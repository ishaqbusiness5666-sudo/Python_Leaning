from flask import Flask,render_template
app = Flask(__name__)
@app.route("/")
def home():
    return "Home page"
@app.route("/About")
def About():
    return "About page"
@app.route("/content")
def content():
    return "contents us page"
`app.run(debug=True)