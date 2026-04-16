import os
from groq import Groq
from dotenv import load_dotenv


load_dotenv()
#Loading API Keey
client = Groq(api_key = os.getenv('GROQ_API_KEY'))

#Store chat conversation
chat_history = []

def ask_with_memory(user_input):

    chat_history.append({'role':'user',
                         'content': user_input})
    
    response = client.chat.completions.create(
        model = 'llama-3.1-8b-instant',
        messages = chat_history
    )
    answer = response.choices[0].message.content

    chat_history.append({'role':'assistant',
                         'content':answer})
    return answer


if __name__ == "__main__":
    while True:
     
     q = input('You: ')
     if q.lower() == 'exit':

        print('BaBye')
        break
     else:
        print('AI assitant',ask_with_memory(q))

    