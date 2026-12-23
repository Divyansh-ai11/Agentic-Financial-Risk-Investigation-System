from fastapi import FastAPI, HTTPException
from agents.graphrag_investigation import investigate

app = FastAPI(
    title="Agentic Financial Risk Investigation API",
    version="1.0"
)

@app.get("/")
def home():
    return {
        "status": "healthy",
        "message": "Financial Risk Investigation API is running"
    }

@app.get("/investigate/{transaction_id}")
def investigate_transaction(transaction_id: str):
    try:
        result = investigate(transaction_id)

        if not result["graph_context"]:
            raise HTTPException(
                status_code=404,
                detail="Transaction not found"
            )

        return result

    except HTTPException:
        raise
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))