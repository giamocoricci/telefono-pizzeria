from flask import Flask, Response
from twilio.twiml.voice_response import VoiceResponse
import random

app = Flask(__name__)

AUDIO_FILES = [
    "https://tuosito.it/audio1.mp3",
    "https://tuosito.it/audio2.mp3",
    "https://tuosito.it/audio3.mp3"
]

@app.route("/voice", methods=["GET","POST"])
def voice():
    audio = random.choice(AUDIO_FILES)
    r = VoiceResponse()
    r.play(audio)
    r.hangup()
    return Response(str(r), mimetype="application/xml")
