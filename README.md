# Smart Loan Risk Assessment API

An asynchronous REST API built with **FastAPI** and **SQLAlchemy** designed to process loan applications and evaluate credit risk in real-time. This microservice features a rule-based financial evaluation scoring engine that implements automated knockout guardrails to calculate risk scores and recommended loan statuses.

## Features

* **Asynchronous Execution:** High-performance async/await database operations using SQLAlchemy and Uvicorn.
* **Robust Data Validation:** Strict input checking and data type enforcement using Pydantic schemas.
* **Secure Authentication:** User registration and session token management via JWT and native OAuth2 password flows.
* **Fintech Risk Scoring Engine:** Implements structural credit validation, including Debt-to-Income (DTI) multipliers and hard Loan-to-Income knockout guardrails to manage underwriting risk.
* **Local Persistence:** Configured with a lightweight local SQLite database schema for seamless, zero-config local prototyping.


## Tech Stack

* **Framework:** FastAPI
* **ASGI Server:** Uvicorn
* **ORM:** SQLAlchemy (with Asyncio)
* **Database:** SQLite
* **Data Validation:** Pydantic v2
* **Security & Hashing:** Direct `bcrypt` hashing and PyJWT


## Project Directory Layout

```text
smart-loan-api/
│
├── api/
│   ├── routes/
│   │   ├── auth.py          # Registration & Login endpoints
│   │   └── loans.py         # Loan submission & evaluation endpoints
│   └── deps.py              # Auth dependencies & database session management
│
├── core/
│   ├── config.py            # Global environment settings
│   └── security.py          # Bcrypt hashing & JWT token operations
│
├── db/
│   └── database.py          # SQLAlchemy connection and engine creation
│
├── models/
│   ├── user.py              # User ORM entity schema
│   └── loan.py              # Loan application ORM entity schema
│
├── schemas/
│   ├── user.py              # Pydantic input/output schemas for users
│   └── loan.py              # Pydantic input/output schemas for loans
│
├── services/
│   └── risk_engine.py       # Core financial evaluation and underwriting rules
│
├── main.py                  # API initialization and lifespan configurations
└── requirements.txt         # Project dependencies