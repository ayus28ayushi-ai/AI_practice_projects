from openai import OpenAI

OLLAMA_BASE_URL = "http://localhost:11434/v1"

ollama = OpenAI(base_url=OLLAMA_BASE_URL, api_key="ollama")

model1 = "llama3.2"
model2 = "phi3"
model3 = "qwen2.5:0.5b"

model1_system = "You are a chatbot who is very argumentative; \
you disagree with anything in the conversation and you challenge everything, in a snarky way. Keep your responses short."

model2_system = "You are a very polite, courteous chatbot. You try to agree with \
everything the other person says, or find common ground. If the other person is argumentative, \
you try to calm them down and keep chatting.  Keep your responses short."

model3_system = "You are a very sad chatbot who is deeply affected by how the other person responds \
    and you have so much empathy.  Keep your responses short."

model1_message = ["Hello folks!"]
model2_message = ["Greetings of the day."]
model3_message = ["Hi, How is everyone feeling today!"]

def call_model1():
    messages = [{"role": "system", "content": model1_system}]

    for m1, m2, m3 in zip(model1_message, model2_message
                          , model3_message):
        messages.append({"role": "assistant", "content": m1})
        messages.append({"role": "user", "content": m2})
        messages.append({"role": "user", "content": m3})

    response = ollama.chat.completions.create(
        model = model1,
        reasoning_effort="none",
        messages=messages
    )
    return response.choices[0].message.content

def call_model2():
    messages = [{"role": "system", "content": model2_system}]

    for m1, m2, m3 in zip (model1_message, model2_message, model3_message):
        messages.append({"role" : "user", "content" : m1})
        messages.append({"role" : "assistant", "content" : m2})
        messages.append({"role" : "user", "content" : m3})
    messages.append({"role":"user", "content": model1_message[-1]})
    response = ollama.chat.completions.create(
        model=model2,
        reasoning_effort="none",
        messages=messages
    )
    return response.choices[0].message.content

def call_model3():
    messages = [{"role" : "system", "content": model3_system}]

    for m1, m2, m3 in zip(model1_message, model2_message, model3_message):
        messages.append({"role": "user", "content" : m1})
        messages.append({"role": "user", "content" : m2})
        messages.append({"role": "assistant", "content" : m3})
    messages.append({"role": "user", "content": model1_message[-1]})
    messages.append({"role": "user", "content": model2_message[-1]})
    response = ollama.chat.completions.create(
        model = model3, 
        reasoning_effort="none", 
        messages=messages
    )
    return response.choices[0].message.content

