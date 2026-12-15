from models import model1_message, model2_message, model3_message
from models import call_model1, call_model2, call_model3

print(f"\nLLAMA 3.2:\n{model1_message[-1]}")
print(f"\nPHI 3:\n{model2_message[-1]}")
print(f"\nQWEN:\n{model3_message[-1]}")

for i in range(5):
    m1_next = call_model1()
    print(f"\nLLAMA 3.2:\n{m1_next}")
    model1_message.append(m1_next)

    m2_next = call_model2()
    print(f"\nPHI 3:\n{m2_next}")
    model2_message.append(m2_next)

    m3_next = call_model3()
    print(f"\nQWEN:\n{m3_next}")
    model3_message.append(m3_next)