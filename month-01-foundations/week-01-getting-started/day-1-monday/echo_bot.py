"""
Day 1 - Echo Bot (Simple Reflex Agent)
Theory: Agent architectures, PEAS framework
Practice: First agent with perception-decision-action loop
"""

class EchoAgent:
    def __init__(self):
        self.name = "Echo Bot"
        self.conversation_count = 0
    
    def perceive(self, user_input):
        """Sensor: Perceive user input"""
        return user_input.strip().lower()
    
    def decide(self, perception):
        """Think: Decide what to do"""
        self.conversation_count += 1
        
        # Simple reflex rules
        if "hello" in perception or "hi" in perception:
            return "greeting"
        elif "bye" in perception:
            return "farewell"
        elif "?" in perception:
            return "question"
        elif "help" in perception:
            return "help"
        else:
            return "echo"
    
    def act(self, action, original_input):
        """Actuator: Take action (respond)"""
        responses = {
            "greeting": f"Hello! I'm {self.name}. How can I help?",
            "farewell": "Goodbye! Have a great day!",
            "question": f"You asked: '{original_input}'. I'm learning to answer questions!",
            "help": "I can greet you, say goodbye, and echo your messages!",
            "echo": f"You said: '{original_input}'"
        }
        return responses.get(action, "I didn't understand that.")
    
    def run(self):
        """Main agent loop"""
        print(f"🤖 {self.name} started! (Type 'bye' to exit)")
        
        while True:
            # Perceive
            user_input = input("\nYou: ")
            
            if not user_input:
                continue
            
            perception = self.perceive(user_input)
            
            # Decide
            action = self.decide(perception)
            
            # Act
            response = self.act(action, user_input)
            print(f"{self.name}: {response}")
            
            # Exit condition
            if action == "farewell":
                print(f"\nTotal conversations: {self.conversation_count}")
                break

if __name__ == "__main__":
    agent = EchoAgent()
    agent.run()
