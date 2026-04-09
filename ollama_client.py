import ollama
import time

messages = []
max_retries = 3
reply = None

def chat(model: str, messages: list) -> str | None:
    max_retries = 3
    for attempt in range(max_retries):
        try:
            response = ollama.chat(model=model, messages=messages)
            return response['message']['content']
        except Exception as e:
            if attempt < max_retries -1:
                print(f"Attempt {attempt + 1} of {attempt}s. retrying...")
                time.sleep(2)
            else:
                print(f"Failed after {max_retries} attempts: {e}")
    return None

while True:
    user_input = input('user > ').strip()
    if user_input.lower() == 'exit':
        print('exiting')
        break
    messages.append({'role':'user', 'content':user_input})
    reply = chat('llama3.2:latest', messages)
    if reply:
        messages.append({'role': 'assistant', 'content': reply})
        print(f"llm  > {reply} ")
    else:
        print("No response")

