
from langchain_huggingface import (
    ChatHuggingFace,
    HuggingFacePipeline
)

from langchain_core.messages import AIMessage, SystemMessage, HumanMessage; 

llm = HuggingFacePipeline.from_model_id(
    model_id="Qwen/Qwen2.5-0.5B-Instruct",
    task="text-generation",
    pipeline_kwargs={
        "max_new_tokens": 256,
        "do_sample": False,
        "return_full_text": False
    }
)

chat_model = ChatHuggingFace(llm=llm)

messages =[
    SystemMessage(content="You are a funny AI Agent")
]

print("------------------Chatbot Started, type 'exit' to stop.--------------------")

while True:
    prompt = input("you: ")
    messages.append(HumanMessage(content =prompt))
    if(prompt.lower() =="exit"):
        print("Good bye!")
        break

    result = chat_model.invoke(messages)
    messages.append(AIMessage(content=result.content))

    print("Bot: ",result.content)
    # print("messages: ", messages)
