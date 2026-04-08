# core/celery_app.py
import os
from celery import Celery
from dotenv import load_dotenv

load_dotenv()

# Get the Redis URL from your .env file
redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")

# Initialize Celery
celery = Celery(
    "techstore_worker",
    broker=redis_url,
    backend=redis_url,
    # <-- THE FIX: Explicitly tell Celery where the file is
    include=['tasks.email_tasks']
)
