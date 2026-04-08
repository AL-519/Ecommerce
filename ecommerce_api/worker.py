# worker.py
from celery import Celery
import time

# Connect to the local Redis instance
celery_app = Celery(
    "ecommerce_tasks",
    broker="redis://redis:6379/0",
    backend="redis://redis:6379/0"
)


@celery_app.task
def generate_monthly_sales_pdf(month: str, year: int):
    print(
        f"📄 [CELERY WORKER] Compiling database records for {month} {year}...")
    time.sleep(10)  # Simulating heavy database queries and PDF rendering
    print(
        f"✅ [CELERY WORKER] PDF generated successfully: sales_{month}_{year}.pdf")
    return f"https://mock-s3-bucket.com/sales_{month}_{year}.pdf"
