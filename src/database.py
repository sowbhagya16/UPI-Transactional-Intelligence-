
import sqlite3

# Connect to our SQLite database.
# If the database does not exist, SQLite creates it.
def get_connection():
    connection = sqlite3.connect("upi_transactions.db")

    # Allows us to access columns by their names.
    connection.row_factory = sqlite3.Row

    return connection


# Create the transactions table.
def create_table():

    connection = get_connection()

    query = """
    CREATE TABLE IF NOT EXISTS transactions (

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        transaction_id TEXT UNIQUE NOT NULL,

        date TEXT NOT NULL,

        description TEXT NOT NULL,

        amount REAL NOT NULL CHECK(amount > 0),

        type TEXT NOT NULL CHECK(type IN ('DEBIT', 'CREDIT')),

        category TEXT NOT NULL,

        payment_method TEXT NOT NULL

    );
    """

    connection.execute(query)

    connection.commit()

    connection.close()


# Insert one transaction into the database.
def insert_transaction(transaction):

    connection = get_connection()

    query = """
    INSERT INTO transactions
    (
        transaction_id,
        date,
        description,
        amount,
        type,
        category,
        payment_method
    )
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """

    connection.execute(
        query,
        (
            transaction["transaction_id"],
            transaction["date"],
            transaction["description"],
            transaction["amount"],
            transaction["type"],
            transaction["category"],
            transaction["payment_method"]
        )
    )

    connection.commit()

    connection.close()


# Retrieve all transactions.
def get_all_transactions():

    connection = get_connection()

    query = "SELECT * FROM transactions ORDER BY date"

    result = connection.execute(query)

    transactions = result.fetchall()

    connection.close()

    return transactions
