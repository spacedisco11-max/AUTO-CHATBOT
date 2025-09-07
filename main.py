
from openai import OpenAI
import random

fallbacks = [
    "Oops! My brain is tired, try again 😅",
    "Uh oh... I lost my train of thought 🚂💨",
    "Error 404: Smartness not found 🤖",
    "Hmm... let me rest a second and try again 💤"
]

client = OpenAI(api_key="YOUR_API_HERE")
def chat_with_gpt(prompt, role = "default"):

    personalities = {
        "default" : "You are a helpful assistant keeping the responses short and sharp",
        "basketball instructor" : " You help the user get better at basketball providing with tips and tricks",
        "tutor" : "You help the user with their studies and make them reach their goals"
    }
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role":"system","content":personalities.get(role, personalities["default"])},
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ["exit", "break", "quit"]:
            break

        try:
            response = chat_with_gpt(user_input)
        except Exception as e:
            print("Error:", e)
            continue

        print("chatbot:", response)

        with open("chat_history.txt", "a", encoding="utf-8") as f:
            f.write(f"You: {user_input}\nBot: {response}\n\n")

