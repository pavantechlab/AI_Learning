import ollama 

model_name="llama3.2:latest"

messages = [
    {
        "role" : "system",
        "content": "You are a freindly assistant."
    }
]

while True :
    user_prompt = input("You: ") 
    if user_prompt == "bye":
        break
    user_role = {"role": "user", "content": user_prompt}

    response = ollama.chat(model = model_name, messages = messages)
    response = response.message.content 

    print("Assistant", response)
    assistent_role = {"role":"assistent", "content":response}

    messages.append(user_role)

