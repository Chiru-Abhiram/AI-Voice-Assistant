import sounddevice as sd
import soundfile as sf
import tempfile
import os
from groq import Groq

from dotenv import load_dotenv
load_dotenv()

sample_rate = 16000
max_duration = 30
samples = sample_rate * max_duration

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

input("Press Enter to start recording...")
print("Recording... Enter to stop.")

def record_audio():
    audio_data = sd.rec(samples , sample_rate , channels=1, dtype='float64')
    input()
    sd.stop()
    print("Recording stopped.")
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    sf.write(tmp.name, audio_data, sample_rate)

    print(f"Audio saved to {tmp.name}")
    return tmp.name


def transcribe(audio_path):
    with open(audio_path, 'rb') as file:
        output = client.audio.transcriptions.create(
            model="whisper-large-v3-turbo",
            file=file,
            response_format="text")
    return output


def think(text):
    output = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful assistant. Provide concise and accurate answers. Keep responses short."
            },
            {
                "role": "user",
                "content": text
            }
        ]
    )

    return output.choices[0].message.content

def speak(text):
    with client.audio.speech.with_streaming_response.create(
        model="canopylabs/orpheus-v1-english",
        voice="troy",
        input=text,
        response_format="wav"
    ) as response:
        response.stream_to_file("output.wav")
    data, sr = sf.read("output.wav")
    sd.play(data, sr)
    sd.wait()
    os.remove("output.wav")

audio = record_audio()
output = transcribe(audio)
response = think(output)
speak(response)
