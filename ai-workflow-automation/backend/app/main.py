from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os, asyncio

from app.services.automation_engine import run_automation

app = FastAPI(title="AI Workflow Automation Engine")

class WorkflowPayload(BaseModel):
    task: str
    text: str = ""

@app.post("/api/workflows/run")
async def execute_workflow(payload: WorkflowPayload):
    try:
        result = await run_automation(payload.dict())
        return {"status": "success", "output": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
