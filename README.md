# UPI Transaction Intelligence

## Overview
UPI Transaction Intelligence is a personal finance analytics project built using Python, SQL, FastAPI, and Streamlit. It analyzes transaction data to provide insights into spending patterns, income, monthly expenses, and potentially duplicate transactions.

The project transforms raw transaction data into meaningful financial insights through a database, analytics functions, REST API endpoints, and an interactive dashboard.

## Features
- Import transaction data from CSV into SQLite
- Track total spending and total income
- Calculate remaining balance
- Analyze category-wise spending
- View monthly spending trends
- Identify high-value transactions
- Flag potentially duplicate transactions for manual verification
- Access analytics through REST API endpoints
- Visualize financial insights using an interactive dashboard

## Tech Stack
- Python
- SQLite
- SQL
- FastAPI
- Streamlit
- Pandas
- Requests
- Uvicorn

## Project Structure
```text
UPI-Transactional-Intelligence/
│
├── data/
│   └── transactions.csv
│
├── src/
│   ├── database.py
│   ├── main.py
│   ├── view_transactions.py
│   ├── analytics.py
│   └── api.py
│
├── dashboard.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Dashboard Insights
- Total spending
- Total income
- Remaining balance
- Category-wise spending chart
- Monthly spending trend chart
- Transaction history
- High-value transaction records
- Possible duplicate transaction alerts

## Installation and Setup

### 1. Clone the repository
```bash
git clone https://github.com/sowbhagya16/UPI-Transactional-Intelligence-
cd UPI-Transactional-Intelligence
```

### 2. Create a virtual environment
```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies
```bash
pip install -r requirements.txt
```

### 5. Import transaction data
```bash
python -m src.main
```

### 6. Start the FastAPI backend
```bash
python -m uvicorn src.api:app
```

API documentation:
```text
http://127.0.0.1:8000/docs
```

### 7. Start the Streamlit dashboard

Open a second terminal:
```bash
streamlit run dashboard.py
```

## API Endpoints

| Endpoint | Description |
|---|---|
| `/` | API welcome message |
| `/transactions` | Retrieve transactions |
| `/spending` | Get total spending |
| `/income` | Get total income |
| `/categories` | Category-wise spending |
| `/monthly-spending` | Monthly spending analysis |
| `/high-value` | High-value transactions |
| `/duplicates` | Potential duplicate transactions |

## Project Purpose
This project demonstrates practical skills in data processing, SQL analytics, backend API development, and dashboard visualization using Python.

## Future Improvements
- Deploy the dashboard and API online
- Add date-range and category filters
- Add transaction search functionality
- Improve duplicate detection logic
- Support uploading new transaction CSV files

## Disclaimer
This project uses sample transaction data for demonstration purposes. Duplicate transaction alerts indicate possible matches and require manual verification.
