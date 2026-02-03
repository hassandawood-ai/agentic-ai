# Day 2 - Theory Notes

## 📚 Topics Covered

### 1. Introduction to LLMs
- **Large Language Models**: Neural networks trained on massive text data
- **How they work**: Transformers architecture (pattern matching at scale)
- **Use cases**: Text generation, Q&A, translation, summarization
- **Limitations**:
  - Hallucinations (making up facts)
  - Knowledge cutoff date
  - No real-time data
  - Token limits

### 2. Prompt Engineering Basics

#### What is a Prompt?
Input text that guides LLM behavior

#### Components:
1. **Instruction**: What you want the LLM to do
2. **Context**: Background information
3. **Examples**: Few-shot demonstrations
4. **Question**: Specific query

#### Good vs Bad Prompts

**Bad**: "Tell me about AI"
- Too vague
- No context
- No format specification

**Good**: "Explain AI in 3 sentences for a 10-year-old, focusing on everyday applications"
- Specific length
- Clear audience
- Focused scope

### 3. Key Parameters

- **Temperature** (0.0 - 1.0):
  - 0.0 = Deterministic, focused
  - 1.0 = Creative, random
  
- **Max Tokens**:
  - Controls response length
  - 1 token ≈ 0.75 words

### 4. System vs User Messages

- **System**: Sets overall behavior/personality
- **User**: Actual user input
- **Assistant**: Model's response

## 🎯 Practice Exercises

### Exercise 1: Write 10 Prompts
Created prompts for:
- Translation
- Summarization
- Code generation
- Creative writing
- Q&A

### Exercise 2: Compare Approaches
- Zero-shot vs Few-shot
- Low vs High temperature
- Short vs Long outputs

## ✅ Key Takeaways
- Clear prompts = better results
- Examples improve accuracy (few-shot)
- Temperature controls creativity
- Free LLM options exist (HuggingFace)
