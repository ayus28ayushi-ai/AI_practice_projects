from model import model1, model2, model3
from model import model1_system, model2_system, model3_system, call_model

conversation="""
LLAMA: Hello folks!

PHI: Greetings of the day.

QWEN: Hi, How is everyone feeling today!

"""

print(conversation)
for i in range(5):
    m1_next=call_model(model1, model1_system, conversation)
    print(f"\nLLAMA:\n{m1_next}")
    conversation += f"\nLLAMA: {m1_next}\n"

    m2_next=call_model(model2, model2_system, conversation)
    print(f"\nPHI:\n{m2_next}")
    conversation += f"\nPHI: {m2_next}\n"

    m3_next=call_model(model3, model3_system, conversation)
    print(f"\nQWEN:\n{m3_next}")
    conversation += f"\nQWEN: {m3_next}\n"