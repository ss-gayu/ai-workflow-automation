# AI Workflow Automation Engine - Backend

Run with:

```
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```


Replace OPENAI_API_KEY in environment or .env with your OpenAI key to use real LLM calls.
Mock responses will be used if no key is provided.