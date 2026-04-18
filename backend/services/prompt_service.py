def build_prompt(input_text: str, context: str, doc_type: str) -> str:
    return f"""
You are a clinical documentation assistant.

Generate a professional {doc_type} using:
- Formal medical tone
- Standard clinical terminology

Patient Data:
{input_text}

Context:
{context}

Output Format:
1. Patient Overview
2. Symptoms
3. Diagnosis
4. Treatment Plan
"""