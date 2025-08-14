import os
from openai import OpenAI
from dotenv import load_dotenv

# 1. Load your OpenAI API key securely
load_dotenv()
openai_api_key = os.getenv('OPENAI_API_KEY')

# 2. Initialize the OpenAI client
client = OpenAI(api_key=openai_api_key)

# 3. Create the helper function
def get_llm_response(prompt: str) -> str:
    """Takes a prompt string and returns the model's response."""
    completion = client.chat.completions.create(
        model="gpt-3.5-turbo-0125",
        messages=[
            {"role": "system", "content": "You are a helpful but concise assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.0,
    )
    response = completion.choices[0].message.content
    return response
