from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
   return "<p>Hello, World!</p>"

@app.route("/greet/<name>")
def greet_user(name):
   return "<h1>Hello!</h1>"

if __name__ == "__main__":
   app.run(debug=True, host="0.0.0.0") 