import os
try:
    import openai
except Exception:
    openai = None

OPENAI_KEY = os.environ.get('OPENAI_API_KEY')

async def generate_text(prompt: str):
    # If OpenAI key available and library installed, call OpenAI directly.
    if OPENAI_KEY and openai:
        openai.api_key = OPENAI_KEY
        resp = openai.ChatCompletion.create(
            model=os.environ.get('OPENAI_MODEL','gpt-4o-mini'),
            messages=[{'role':'user','content':prompt}]
        )
        return resp['choices'][0]['message']['content']
    # Fallback: simple mock summarization/extraction
    if len(prompt) > 400:
        return prompt[:400] + " ... [truncated mock response]"
    return "MOCK_RESPONSE: " + prompt[:200]
