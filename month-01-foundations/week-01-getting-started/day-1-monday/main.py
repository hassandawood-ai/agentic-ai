"""
Day 1: First OpenAI API Call
Theory: Agent basics, PEAS framework, Agent architectures
Practice: Setup environment and make first API call
"""

import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def first_api_call():
    """Make your first API call to OpenAI"""
    
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Say hello and introduce yourself!"}
        ]
    )
    
    return response.choices[0].message.content

if __name__ == "__main__":
    print("🚀 Making first API call...")
    result = first_api_call()
    print(f"\n✅ Response:\n{result}")
    print("\n🎉 Congratulations! You've made your first API call!")
