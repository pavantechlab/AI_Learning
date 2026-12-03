import ollama 

model_name="llama3.2:latest"

messages = [
    {
        "role" : "system",
        "content": "you are a strick university professor answer in 3 bullets points"
    },
    {
        "role":"user",
        "content":"what is AI?"
    }
]

response = ollama.chat(model = model_name, messages = messages)

print(response.message.content)