from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# This tells the brain what the incoming code will look like
class CodeSnippet(BaseModel):
    code: str

@app.get("/")
def wake_up():
    return {"message": "The Lego Inspector API is awake and listening!"}

# This is the actual inspector logic
@app.post("/inspect")
def inspect_code(snippet: CodeSnippet):
    issues = []
    
    # Rule 1: Catching a dangerous weak block (Security)
    if "eval(" in snippet.code:
        issues.append({"type": "Security Risk", "message": "Never use 'eval()'. It allows malicious commands."})
        
    # Rule 2: Catching a missing door (Incomplete code)
    if "TODO" in snippet.code:
        issues.append({"type": "Missing Block", "message": "You left a 'TODO' in the code. Finish it."})
        
    if len(issues) == 0:
        return {"status": "Passed", "message": "This Lego house looks solid!"}
    else:
        return {"status": "Failed", "issues": issues}