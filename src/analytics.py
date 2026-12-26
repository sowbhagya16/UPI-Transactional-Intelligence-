
from src.database import get_connection


# Calculate total money spent.
def get_total_spending():

    connection = get_connection()

    query = """
    SELECT SUM(amount)
    FROM transactions
    WHERE type = 'DEBIT'
    """

    result = connection.execute(query)

    total = result.fetchone()[0]

    connection.close()

    return total or 0


# Calculate total money received.
def get_total_income():

    connection = get_connection()

    query = """
    SELECT SUM(amount)
    FROM transactions
    WHERE type = 'CREDIT'
    """

    result = connection.execute(query)

    total = result.fetchone()[0]

    connection.close()

    return total or 0


# Calculate spending in each category.
def get_category_spending():

    connection = get_connection()

    query = """
    SELECT category, SUM(amount) AS total_spending
    FROM transactions
    WHERE type = 'DEBIT'
    GROUP BY category
    ORDER BY total_spending DESC
    """

    result = connection.execute(query)

    rows = result.fetchall()

    connection.close()

    return rows


# Calculate monthly spending.
def get_monthly_spending():

    connection = get_connection()

    query = """
    SELECT
        strftime('%Y-%m', date) AS month,
        SUM(amount) AS total_spending
    FROM transactions
    WHERE type = 'DEBIT'
    GROUP BY month
    ORDER BY month
    """

    result = connection.execute(query)

    rows = result.fetchall()

    connection.close()

    return rows


# Find possible duplicate payments.
def get_possible_duplicates():

    connection = get_connection()

    query = """
    SELECT
        a.transaction_id AS transaction_1,
        b.transaction_id AS transaction_2,
        a.description,
        a.amount,
        a.date AS date_1,
        b.date AS date_2

    FROM transactions a

    JOIN transactions b
        ON a.id < b.id

    WHERE
        a.type = 'DEBIT'
        AND b.type = 'DEBIT'
        AND a.description = b.description
        AND a.amount = b.amount
        AND ABS(julianday(a.date) - julianday(b.date)) <= 3
    """

    result = connection.execute(query)

    rows = result.fetchall()

    connection.close()

    return rows


# Find merchants with repeated transactions.
def get_repeated_merchants():

    connection = get_connection()

    query = """
    SELECT
        description,
        COUNT(*) AS transaction_count,
        SUM(amount) AS total_spending

    FROM transactions

    WHERE type = 'DEBIT'

    GROUP BY description

    HAVING COUNT(*) >= 2

    ORDER BY transaction_count DESC
    """

    result = connection.execute(query)

    rows = result.fetchall()

    connection.close()

    return rows


# Find transactions above a given amount.
def get_high_value_transactions(threshold=1000):

    connection = get_connection()

    query = """
    SELECT *
    FROM transactions
    WHERE type = 'DEBIT'
    AND amount >= ?
    ORDER BY amount DESC
    """

    result = connection.execute(query, (threshold,))

    rows = result.fetchall()

    connection.close()

    return rows


if __name__ == "__main__":

    print("\n===== UPI TRANSACTION INTELLIGENCE =====")

    print("\nTotal Spending:")
    print(get_total_spending())

    print("\nTotal Income:")
    print(get_total_income())

    print("\nCategory-wise Spending:")
    for row in get_category_spending():
        print(dict(row))

    print("\nMonthly Spending:")
    for row in get_monthly_spending():
        print(dict(row))

    print("\nPossible Duplicate Payments:")
    for row in get_possible_duplicates():
        print(dict(row))

    print("\nRepeated Merchants:")
    for row in get_repeated_merchants():
        print(dict(row))

    print("\nHigh Value Transactions:")
    for row in get_high_value_transactions():
        print(dict(row))
