from fastapi import FastAPI

from backend.app.api.v1.etl_pipeline import router as etl_pipeline_router

app = FastAPI(title="Data Pipeline Video Gateway")
app.include_router(etl_pipeline_router)