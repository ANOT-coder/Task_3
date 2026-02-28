def build_prompt(chunks, question):
    """
    Build a prompt for FLAN-T5 using its native QA format
    """
    context = chunks[0]
    
    # FLAN-T5 QA format
    prompt = f"""
Answer this question based on the text. 
Text: {context}
Question: {question}
Answer:"""
    return prompt.strip()