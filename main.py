# Assessments 04 - 08: AgentSphere Python AI Service (Pipeline, Gateway, Orchestration & Safety)
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uuid

app = FastAPI(title="AgentSphere AI Service")

class AgentExecutionRequest(BaseModel):
    tenant_id: str
    agent_id: str
    prompt: str
    max_steps: int = 5

# Assessment 04: Basic Prompt-Injection Safeguard
BLOCKED_PATTERNS = ["ignore previous instructions", "system prompt", "drop table"]

def validate_prompt_safety(prompt: str):
    lower_prompt = prompt.lower()
    for pattern in BLOCKED_PATTERNS:
        if pattern in lower_prompt:
            raise HTTPException(status_code=403, detail="Prompt injection attempt blocked.")

# Assessment 05: Knowledge Document Ingestion & Chunking
@app.post("/api/ai/ingest")
def ingest_document(tenant_id: str, content: str):
    chunks = [content[i:i+500] for i in range(0, len(content), 500)]
    return {"tenant_id": tenant_id, "chunks_created": len(chunks), "status": "indexed"}

# Assessments 06 - 08: Model Gateway & Bounded Orchestration Engine
@app.post("/api/ai/execute")
def execute_agent(req: AgentExecutionRequest):
    validate_prompt_safety(req.prompt)
    trace_id = str(uuid.uuid4())
    # Simulated bounded multi-step provider execution
    return {
        "trace_id": trace_id,
        "tenant_id": req.tenant_id,
        "provider": "mock-llm-adapter-v1",
        "steps_executed": 1,
        "output": f"Processed safely for tenant {req.tenant_id}: {req.prompt[:50]}..."
    }