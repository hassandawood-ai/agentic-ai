"""
Day 3 - Prompt Library
Reusable prompt templates for different tasks
"""

class PromptLibrary:
    
    @staticmethod
    def zero_shot(task, input_text):
        """Simple direct prompt"""
        return f"Task: {task}\n\nInput: {input_text}\n\nOutput:"
    
    @staticmethod
    def few_shot(task, examples, input_text):
        """Prompt with examples"""
        prompt = f"Task: {task}\n\n"
        prompt += "Examples:\n"
        
        for i, (input_ex, output_ex) in enumerate(examples, 1):
            prompt += f"\nExample {i}:\nInput: {input_ex}\nOutput: {output_ex}\n"
        
        prompt += f"\nNow complete this:\nInput: {input_text}\nOutput:"
        return prompt
    
    @staticmethod
    def chain_of_thought(question):
        """Add reasoning step"""
        return f"{question}\n\nLet's solve this step by step:"
    
    @staticmethod
    def role_based(role, task, context):
        """Assign role to AI"""
        return f"You are {role}.\n\nTask: {task}\n\nContext: {context}\n\nResponse:"
    
    @staticmethod
    def structured_output(task, format_type, input_text):
        """Request specific format"""
        formats = {
            "json": "Respond in JSON format with keys and values.",
            "list": "Respond as a numbered list.",
            "table": "Respond as a markdown table.",
            "summary": "Respond in 3 sentences or less."
        }
        
        format_instruction = formats.get(format_type, "")
        
        return f"Task: {task}\n\n{format_instruction}\n\nInput: {input_text}\n\nOutput:"

# Demo
if __name__ == "__main__":
    lib = PromptLibrary()
    
    print("ZERO-SHOT:")
    print(lib.zero_shot("Translate to French", "Hello"))
    
    print("\nFEW-SHOT:")
    examples = [("dog", "animal"), ("car", "vehicle")]
    print(lib.few_shot("Classify", examples, "airplane"))
    
    print("\nCHAIN-OF-THOUGHT:")
    print(lib.chain_of_thought("What is 15% of 240?"))
