from fastapi import FastAPI
from api import orders, reports, auth, products, cart, users, admin
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="E-Commerce API")

# Register the routers
app.include_router(orders.router)
app.include_router(reports.router)
app.include_router(auth.router)
app.include_router(products.router)
app.include_router(cart.router)
app.include_router(users.router)
app.include_router(admin.router)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins (good for local testing)
    allow_credentials=False,
    allow_methods=["*"],  # Allows all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allows all headers
)


@app.get("/")
def root():
    return {"message": "Welcome to the E-Commerce Order API!"}
