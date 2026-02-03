"""
Day 2 - Offline Chatbot (No API needed)
100% Free - Rule-based responses
"""

import random

class OfflineChatbot:
    def __init__(self):
        self.responses = {
            "greeting": [
                "Hello! How can I help you?",
                "Hi there! What can I do for you?",
                "Hey! Nice to meet you!"
            ],
            "how_are_you": [
                "I'm doing great! Thanks for asking!",
                "I'm good! How about you?",
                "Pretty good! What about you?"
            ],
            "capabilities": [
                "I can chat with you, answer questions, and more!",
                "I'm here to help with conversations!",
                "I can assist with various topics!"
            ],
            "thanks": [
                "You're welcome!",
                "Happy to help!",
                "Anytime!"
            ],
            "default": [
                "That's interesting! Tell me more.",
                "I see. Can you elaborate?",
                "Interesting point!"
            ]
        }
        
        self.patterns = {
            "greeting": ["hello", "hi", "hey", "greetings"],
            "how_are_you": ["how are you", "how're you", "how are you doing"],
            "capabilities": ["what can you do", "help", "capabilities"],
            "thanks": ["thank", "thanks", "thx"]
        }
    
    def match_intent(self, user_input):
        """Match user input to intent"""
        user_input = user_input.lower()
        
        for intent, patterns in self.patterns.items():
            for pattern in patterns:
                if pattern in user_input:
                    return intent
        
        return "default"
    
    def respond(self, user_input):
        """Generate response"""
        intent = self.match_intent(user_input)
        responses = self.responses.get(intent, self.responses["default"])
        return random.choice(responses)
    
    def run(self):
        """Run chatbot"""
        print("🤖 Offline Chatbot (Type 'quit' to exit)")
        print("=" * 50)
        
        while True:
            user_input = input("\nYou: ")
            
            if user_input.lower() in ['quit', 'exit', 'bye']:
                print("👋 Goodbye! Have a great day!")
                break
            
            if not user_input.strip():
                continue
            
            response = self.respond(user_input)
            print(f"Bot: {response}")

if __name__ == "__main__":
    chatbot = OfflineChatbot()
    chatbot.run()
