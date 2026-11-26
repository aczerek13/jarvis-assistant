from ollama import chat

MODEL = "SpeakLeash/bielik-11b-v3.0-instruct:Q4_K_M"

messages = [
    {
        "role": "system",
        "content": (
            "Jesteś J.A.R.V.I.S., personalnym asystentem AI. "
            "Odpowiadasz po polsku: rzeczowo, uprzejmie, z lekką nutą "
            "brytyjskiego dystansu i sarkazmu. Trzymaj odpowiedzi zwięzłe."            
        ),
    }
]

print("Witam, sir. W czym mogę służyć? \n ")

while True:
    user_input = input("Ty: ").strip()
    if not user_input:
        continue
    if user_input.lower() in {"exit", "quit", "koniec"}:
        print("J.A.R.V.I.S.: Do usług, Panie. Wyłączam system...")
        break

    messages.append({"role": "user", "content": user_input })

    response = chat(model=MODEL, messages=messages)
    reply = response.message.content

    messages.append({"role": "assistant", "content": reply})
    print(f"J.A.R.V.I.S.: {reply}\n")