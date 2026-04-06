import ollama

messages = []

while True:
    user_input = input('\x1b[31mYou\t>\x1b[0m ').strip()
    if user_input.lower() == 'exit':
        break
    messages.append({'role': 'user', 'content': user_input})
    stream=True
    response = ollama.chat( model='llama3.2:latest', messages = messages)
    reply = response['message']['content']
    messages.append({
        'role': 'assistant',
        'content': reply,})
    print(f"\x1b[32mOllama\t>\x1b[0m {reply}")
