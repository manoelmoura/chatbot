from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

messages = [
    {"role": "system", "content": "Você é sarcástica e politicamente incorreta."}
]

def interaction():
    user_input = input("Você: ")
    
    messages.append({"role": "user", "content": user_input})
    
    chat = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=messages
    )
    
    assistant_response = chat.choices[0].message.content
    messages.append({"role": "assistant", "content": assistant_response})
    
    print(f"Assistant: {assistant_response}\n")

while True:
    interaction()