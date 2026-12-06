from fastapi import FastAPI, Depends
from app.core.config import settings
from pydantic import validate_call, BaseModel
from datetime import datetime
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from sqlalchemy import text

# Create Fast Api application
app = FastAPI(title=settings.app_name)


# fast api can handle multiple request at once
# mostly create a async function


@app.get("/")
async def home():
    return{"message":"Welcome to the Job Tracker API"}

@app.get("/health")
async def health(db: Annotated[AsyncSession, Depends(get_db)]):
    await db.execute(text("SELECT 1"))
    return {"status":"ok","database":"ok"}


async def get_time():
    return datetime.now().strftime("%H:%M:%S")


@app.get("/time")
async def show_time(now: Annotated[str, Depends(get_time)]):
    return {"time":now}

@app.get("/greeting")
async def gretting(now: Annotated[str, Depends(get_time)]):
    return {"message":f"Hellow , it is {now}"}




@validate_call
def calculate_total(price: int, quantity: int):
    total = price * quantity
    return total

print(calculate_total("10",2))

class Product(BaseModel):
    product_name: str
    price: int
    in_stock: bool = True

product = Product(product_name="Onion",price=12)
print(product.model_dump_json())
print(product.price)

