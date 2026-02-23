from flask import Flask, Response
from twilio.twiml.voice_response import VoiceResponse
import random

app = Flask(__name__)

AUDIO_FILES = [
    "https://cdn.shopify.com/s/files/1/0682/6370/6908/files/audio1.mp3",
    "https://cdn.shopify.com/s/files/1/0682/6370/6908/files/audio2.mp3",
    "https://cdn.shopify.com/s/files/1/0682/6370/6908/files/audio3.mp3"
]

@app.route("/voice", methods=["GET","POST"])
def voice():
    audio = random.choice(AUDIO_FILES)
    r = VoiceResponse()
    r.play(audio)
    r.hangup()
    return Response(str(r), mimetype="application/xml")
