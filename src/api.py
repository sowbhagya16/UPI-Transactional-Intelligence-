
from fastapi import FastAPI
from src.database import get_connection
from src.analytics import (
    get_total_spending,
    get_total_income,
    get_category_spending,
    get_monthly_spending,
    get_high_value_transactions,
    get_possible_duplicates
)

app = FastAPI(title="UPI Transaction Intelligence API")


@app.get("/")
def home():
    return {"message": "UPI Transaction Intelligence API is running"}


@app.get("/transactions")
def all_transactions():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM transactions ORDER BY date DESC")
    transactions = cursor.fetchall()

    connection.close()

    return [dict(row) for row in transactions]


@app.get("/spending")
def spending():
    return {"total_spending": get_total_spending()}


@app.get("/income")
def income():
    return {"total_income": get_total_income()}


@app.get("/categories")
def categories():
    return [dict(row) for row in get_category_spending()]


@app.get("/monthly-spending")
def monthly_spending():
    return [dict(row) for row in get_monthly_spending()]


@app.get("/high-value")
def high_value():
    return [dict(row) for row in get_high_value_transactions()]


@app.get("/duplicates")
def duplicates():
    return [dict(row) for row in get_possible_duplicates()]
