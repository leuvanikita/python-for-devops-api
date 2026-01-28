from fastapi import FastAPI
from routers import metrics, aws


app = FastAPI(
    title="Internal Devops Utilities API",
    description="This is an Internal API Utilities App for Monitoring metrics(cpu,memory,disk), AWS usage, Log Analysis, etc.",
    version="1.0.0",
    docs_url="/docs", # default /docs
    redoc_url="/redocs"
)

@app.get("/")
def hello():
    """
    Hello App API
    """
    return {
        "message": "Hello World! Good Morning"
    }

app.include_router(metrics.router)
app.include_router(aws.router, prefix="/aws")