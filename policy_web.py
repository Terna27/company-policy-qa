"""Run from the company-policy-qa project root."""
import os
from pathlib import Path
import uvicorn
from fastapi.responses import FileResponse
from main import app


@app.get("/assistant", include_in_schema=False)
def policy_assistant():
    return FileResponse(Path(__file__).with_name("policy.html"))


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=int(os.getenv("PORT", "8000")))
