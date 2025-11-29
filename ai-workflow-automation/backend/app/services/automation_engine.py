from .openai_client import generate_text
import asyncio

async def run_automation(payload: dict):
    task = payload.get('task')
    text = payload.get('text','')
    if task == 'summarize':
        return await generate_text(f"Summarize this:\n{text}")
    if task == 'extract':
        return await generate_text(f"Extract key points from:\n{text}")
    if task == 'health_check':
        return {'status':'ok','service':'automation_engine'}
    return {'error':'unknown task'}
