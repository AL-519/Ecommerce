# 🚀 TechStore E-Commerce Platform

Hey there! Welcome to the repository for **TechStore**, a fully functional, full-stack e-commerce platform built to handle everything from user authentication to real-time inventory management. 


## 🛠️ The Tech Stack

* **Frontend:** Next.js (App Router), React, Tailwind CSS
* **Backend:** FastAPI, Python, SQLAlchemy, PostgreSQL
* **Background Workers:** Celery, Redis (Upstash)
* **Security:** JWT (JSON Web Tokens), OAuth2 Password Flow, Bcrypt Hashing

## ✨ What can it do?

* **Smart Authentication:** Secure signup and login flow.
* **Dynamic Storefront:** Client-side search, real-time price filtering, and sorting algorithms.
* **Interactive Cart:** Add, remove, and adjust quantities with real-time total calculations.
* **Order History:** Users can view their past purchases and receipts.
* **Asynchronous Emails:** Uses Celery and Redis to fire HTML order confirmation emails in the background without slowing down the API response time.
* **Secret Admin Dashboard:** Role-based access to view system revenue, track verified buyers, and manage (Create, Update, Delete) the store's inventory.

---

## 🚦 How to Run the Project Locally

You can spin this project up in two ways: using **Docker** (the easiest way if you don't want to install databases) or natively using a **Python Virtual Environment** (great if you want to avoid Docker Desktop overhead).

### First Things First: Environment Variables

Whichever method you choose, you need to set up your `.env` files first.

**1. Backend:** In the root of your Python backend folder, create a `.env` file:
```env
# Database connection string (Use a local Postgres URL or a cloud URL like Neon/Supabase)
DATABASE_URL=postgresql://user:password@host/db

# Comma-separated list of emails that get Admin Dashboard access!
ADMIN_EMAILS=your@email.com, boss@email.com

# Security keys (Change this in production)
SECRET_KEY=your_super_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

2. Frontend: In the root of your storefront (Next.js) folder, create a .env.local file:
NEXT_PUBLIC_API_URL=[http://127.0.0.1:8000](http://127.0.0.1:8000)




Option A: The Native Way (Python venv) 🐍
Use this if you want to run things directly on your machine without Docker.

1. Set up your Database
You will need a PostgreSQL database. You can either install Postgres locally, or spin up a free cloud database in 30 seconds using a service like Neon.tech. Add that URL to your backend .env file.

2. Start the Backend
Open your terminal in the backend folder and run:

# Create a virtual environment
python -m venv venv

# Activate it (Windows)
venv\Scripts\activate
# Activate it (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the database seeder (Creates your tables and dummy products)
python seed.py

# Boot up the server!
uvicorn main:app --reload
(Check out the auto-generated API docs at http://127.0.0.1:8000/docs)

3. Start the Frontend
Open a second terminal in the storefront folder:

npm install
npm run dev

4. Run this in another terminal
celery -A core.celery_app worker --pool=solo --loglevel=info



Option B: The Docker Way 🐳
Use this if you want Docker to handle the database and Python environment for you.

Make sure Docker Desktop is running, then open your terminal in the root of the project (where your docker-compose.yml lives) and run:

docker-compose up --build -d

Docker will pull down PostgreSQL, build the FastAPI backend, network them together, and start them in the background.
Once the backend is alive, navigate to your storefront folder and start Next.js:

npm install
npm run dev
