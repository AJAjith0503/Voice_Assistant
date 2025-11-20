import openai
import os

# Set your OpenAI API key
openai.api_key = os.getenv("OPENAI_API_KEY") or "your-openai-api-key-here"

def ask_openai(question):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",  # or "gpt-4" if you have access
            messages=[
                {"role": "system", "content": "You are a helpful voice assistant."},
                {"role": "user", "content": question}
            ]
        )
        answer = response.choices[0].message['content']
        return answer.strip()
    except Exception as e:
        return f"Error talking to OpenAI: {str(e)}"
