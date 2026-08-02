from ollama import chat 
from ollama import ChatResponse 
import os
# can use this to get chat response
response : ChatResponse = chat(model='qwen2.5-coder:7b',messages=[])


# for streaming responses wwe can just pass stream=True as argument in the chat function and can be iterated as follows

for chunk in stream:
    print(chunk['message']['content'],end='',flush=True)

# for large models we can use cloud offloading
from ollama import Client

client = Client(
    host="https://ollama.com",
    headers={'Authorization':'Bearer '+os.environ.get('OLLAMA_API_KEY')}
)

messages = []

for part in client.chat('model-name',messages=messages,stream=True):
    print(part.message.content,end='',flush=True)


# creating custom Client
from ollama import Client

client = Client(
    host='http://localhost:11434',
    headers={} # we can put our custom headers here
)


response = client.chat(model='qwen2.5-coder:7b',messages=[])

# creating Async Client

improt asyncio
from ollama import AsyncClient

async def chat():
    message  = { } # create your message here 
    response = await AsyncClient().chat(model='qwen2.5-coder:7b',messages=[message])

asyncio.run(chat())

# stream=True flag would generate Python Asynchronous generator

# below are some Ollama REST API Functions 
import ollama
#1. chat ( covered above )
#2. Generate
ollama.generate(model='qwen2.5-coder:7b',prompt='')

#3. List 
ollama.list()

#4.Show 
ollama.show()

#5. Create
ollama.create(model='example_model',from_="gemma3",system="You are a electron orbiting hydrogen atom")

#6. Copy 
ollama.copy('gemma3','user/gemma3')

#7. Delete
ollama.delete('gemma3')

#8. Pull
ollama.pull('gemma3')

#.9. Push 
ollama.push('gemma3')

#10. embed
ollama.embed(model='gemma3',input='')

# 11. embed(batch)
ollama.embed(model='gemma3',input=[])

# 12. Ps
ollama.ps()



