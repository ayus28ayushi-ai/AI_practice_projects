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

def call_model(model, system_prompt, conversation):
   
   user_prompt = f"""
    You are participating in a conversation with two other chatbots.
    The conversation so far is:
    {conversation}
    Now, respond with what you would like to say next,
    staying true to your personality.
    """
   response=ollama.chat.completions.create(
      model=model,
      messages=[
         {"role":"system", "content": system_prompt},
         {"role": "user", "content": user_prompt}
      ]
   )
   return response.choices[0].message.content