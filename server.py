from flask import Flask, jsonify
from flask_cors import CORS
import random
import os

app = Flask(__name__)
CORS(app)

stories = {
"horror":[
"A shadow moved in the dark hallway.",
"The mirror suddenly showed another face."
],

"action":[
"The soldier jumped into enemy territory.",
"A masked fighter entered the arena."
],

"fantasy":[
"A wizard discovered an ancient spellbook.",
"A dragon woke after centuries."
],

"scifi":[
"A signal from space changed humanity.",
"A robot became self-aware."
]
}

@app.route("/story/<genre>")
def story(genre):
    if genre in stories:
        return jsonify({"story": random.choice(stories[genre])})
    return jsonify({"story":"Genre not found"})

port = int(os.environ.get("PORT", 5000))
app.run(host="0.0.0.0", port=port)