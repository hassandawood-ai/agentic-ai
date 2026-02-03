"""
Day 2 - LLM Chatbot using Free Hugging Face API
Theory: LLMs, Prompt Engineering basics
Practice: First chatbot with language model
"""

import os
from huggingface_hub import InferenceClient
from dotenv import load_dotenv

load_dotenv()

class SimpleChatbot:
    def __init__(self):
        self.client = InferenceClient(
            token=os.getenv('HF_TOKEN')
        )
        # Free model (fast, good quality)
        self.model = "microsoft/DialoGPT-medium"
        self.conversation_history = []
    
    def chat(self, user_message):
        """Send message and get response"""
        
        # Add to history
        self.conversation_history.append(f"User: {user_message}")
        
        # Create prompt with history
        prompt = "\n".join(self.conversation_history[-6:])  # Last 3 exchanges
        prompt += "\nBot:"
        
        # Get response
        response = self.client.text_generation(
            prompt,
            model=self.model,
            max_new_tokens=100,
            temperature=0.7,
            return_full_text=False
        )
        
        # Add to history
        self.conversation_history.append(f"Bot: {response}")
        
        return response
    
    def run(self):
        """Run chatbot"""
        print("🤖 Simple Chatbot (Type 'quit' to exit)")
        print("=" * 50)
        
        while True:
            user_input = input("\nYou: ")
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("👋 Goodbye!")
                break
            
            if not user_input.strip():
                continue
            
            try:
                response = self.chat(user_input)
                print(f"Bot: {response}")
            except Exception as e:
                print(f"Error: {e}")
                print("Check your HF_TOKEN in .env file")

if __name__ == "__main__":
    chatbot = SimpleChatbot()
    chatbot.run()
