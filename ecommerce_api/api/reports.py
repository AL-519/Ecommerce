# api/reports.py
from fastapi import APIRouter
from worker import generate_monthly_sales_pdf

router = APIRouter(prefix="/reports", tags=["Reports"])


@router.post("/generate")
def request_sales_report(month: str, year: int):
    # .delay() sends the job to Redis. FastAPI immediately moves on.
    task = generate_monthly_sales_pdf.delay(month, year)

    return {
        "message": "Report generation has been queued.",
        "task_id": task.id,
        "status_check_url": f"/reports/status/{task.id}"
    }
