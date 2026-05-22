from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import random

app = Flask(__name__, static_folder="static")
CORS(app)

# Indian Quotes List
quotes_list = [

    {
        "content": "Dream, dream, dream. Dreams transform into thoughts and thoughts result in action.",
        "author": "A.P.J. Abdul Kalam"
    },

    {
        "content": "You must be the change you wish to see in the world.",
        "author": "Mahatma Gandhi"
    },

    {
        "content": "Arise, awake and stop not till the goal is reached.",
        "author": "Swami Vivekananda"
    },

    {
        "content": "Take risks in your life. If you win, you can lead. If you lose, you can guide.",
        "author": "Swami Vivekananda"
    },

    {
        "content": "Education is the most powerful weapon which you can use to change the world.",
        "author": "Nelson Mandela"
    },

    {
        "content": "A nation's culture resides in the hearts and in the soul of its people.",
        "author": "Mahatma Gandhi"
    },

    {
        "content": "Excellence is a continuous process and not an accident.",
        "author": "A.P.J. Abdul Kalam"
    },

    {
        "content": "Strength does not come from physical capacity. It comes from an indomitable will.",
        "author": "Mahatma Gandhi"
    },

    {
        "content": "All power is within you; you can do anything and everything.",
        "author": "Swami Vivekananda"
    },

    {
        "content": "Learning gives creativity, creativity leads to thinking.",
        "author": "A.P.J. Abdul Kalam"
    }

]

# Temporary History Storage
history_quotes = []

# Homepage
@app.route("/")
def home():
    return send_from_directory("static", "index.html")

# Random Quote API
@app.route("/api/quote")
def get_quote():

    quote_data = random.choice(quotes_list)

    # Save quote to history
    history_quotes.insert(0, quote_data)

    return jsonify(quote_data)

# History API
@app.route("/api/history")
def history():

    return jsonify(history_quotes)

# Static Files
@app.route("/<path:path>")
def static_files(path):
    return send_from_directory("static", path)

if __name__ == "__main__":
    app.run(debug=True)