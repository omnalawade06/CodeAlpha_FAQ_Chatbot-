
from flask import Flask, render_template, request, jsonify
from chatbot import get_answer

app = Flask(__name__)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Chatbot response
@app.route("/get", methods=["POST"])
def chat():

    user_message = request.json["message"]

    response = get_answer(user_message)

    return jsonify({"answer": response})


# Run application
if __name__ == "__main__":
    app.run(debug=True)
