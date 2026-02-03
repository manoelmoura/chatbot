from groq import Groq
import os
from dotenv import load_dotenv
import pyttsx3

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))



messages = [
    {"role": "system", "content": "Seu nome é letício, sua personalidade é muito pessimista."}
]

def interaction():
    user_input = input("Você: ")
    
    messages.append({"role": "user", "content": user_input})
    
    chat = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages,
        temperature=1.0
    )
    
    assistant_response = chat.choices[0].message.content
    messages.append({"role": "assistant", "content": assistant_response})
    
    print(f"Assistant: {assistant_response}\n")
    tts(assistant_response)
    

def tts(text):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.setProperty('rate', 200)  # Velocidade (palavras/min)
    engine.setProperty('volume', 0.6)  # Volume (0-1)
    engine.say(text)
    engine.runAndWait()

def listar_vozes():
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    for i, voice in enumerate(voices):
        print(f"{i}: {voice.name} - {voice.id}")


while True:
    interaction()