# Limit Order Book (LOB) Microstructure & Optimal Execution Simulator

A Python-based financial market simulation platform designed to replicate core exchange operations, including order management, limit order matching, market microstructure analysis, and algorithmic trade execution.

The system simulates a financial exchange where buyers and sellers submit orders, a matching engine executes compatible orders, and execution algorithms optimize large trades to minimize execution costs.

## Project Overview

The Limit Order Book (LOB) Microstructure & Optimal Execution Simulator is designed to demonstrate how electronic financial markets operate internally.

The platform maintains a real-time order book containing buy and sell orders, processes incoming market events, matches orders based on price-time priority, and evaluates different algorithmic execution strategies.

The primary objective is to build a scalable, modular Python backend capable of simulating exchange operations and analyzing execution performance.

## Key Features

### 1. Limit Order Book Management
- Maintain buy and sell order books.
- Support limit and market orders.
- Implement price-time priority.
- Track best bid and best ask.
- Support order cancellation and modification.
- Handle partial order execution.

### 2. Matching Engine
- Match compatible buy and sell orders.
- Execute orders based on price-time priority.
- Generate trade execution records.
- Maintain order lifecycle and execution status.
- Handle multiple price levels.

### 3. Market Microstructure Analytics
- Bid-ask spread calculation.
- Market depth analysis.
- Order book imbalance.
- Mid-price calculation.
- Market volatility analysis.
- Market impact measurement.

### 4. Optimal Execution Strategies
- TWAP (Time Weighted Average Price).
- VWAP (Volume Weighted Average Price).
- POV (Percentage of Volume).
- Almgren-Chriss optimal execution model.

### 5. Performance Analytics
- Average execution price.
- Execution slippage.
- Implementation shortfall.
- Order fill rate.
- Market impact.
- Execution strategy comparison.

### 6. Backend Infrastructure
- REST APIs using FastAPI.
- PostgreSQL for persistent storage.
- Redis for caching and real-time state access.
- Asynchronous processing.
- WebSocket-based market updates.
- Docker-based deployment.

## System Architecture

```text
                  Client / Dashboard
                          |
                          |
                    FastAPI Backend
                          |
                  Order Management
                          |
                 Matching Engine
                          |
                   Limit Order Book
                          |
                    Trade Events
                          |
             Execution & Analytics
                          |
              Strategy Evaluation
                          |
              PostgreSQL / Redis
```

## Technology Stack

| Category | Technology |
|---|---|
| Programming Language | Python 3.10+ |
| Backend Framework | FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy / SQLModel |
| Cache | Redis |
| Data Processing | NumPy, Pandas |
| Optimization | SciPy |
| Real-time Communication | WebSockets |
| Testing | Pytest |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Cloud | AWS |

## Project Structure

```text
lob-execution-simulator/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── market_data/
│   ├── strategies/
│   ├── analytics/
│   ├── schemas/
│   ├── services/
│   ├── database/
│   ├── cache/
│   └── main.py
│
├── tests/
│   ├── unit/
│   └── integration/
│
├── docs/
├── scripts/
├── .github/
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
├── .env.example
└── README.md
```

## Team Responsibilities

The project is developed collaboratively by three Python developers.

| Member | Responsibility | Ownership |
|---|---|---|
| Member 1 | Backend Development | FastAPI, PostgreSQL, Redis, API integration |
| Member 2 | Core Engine Development | Order Book, Matching Engine, Market Data |
| Member 3 | Execution & Analytics | TWAP, VWAP, POV, Market Analytics |

All members contribute to testing, code reviews, documentation, and integration.

## Development Workflow

We follow a feature-branch Git workflow.

- `main` – Stable and production-ready code.
- `develop` – Integration branch for ongoing development.
- `feature/*` – Individual development branches.

All changes are submitted through Pull Requests and reviewed before merging.

## Getting Started

### Prerequisites

- Python 3.10+
- Git
- Docker and Docker Compose
- PostgreSQL
- Redis

### Clone the Repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd lob-execution-simulator
```

### Create Virtual Environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

Activate on Linux/macOS:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -e ".[dev]"
```

### Configure Environment Variables

Copy `.env.example` to `.env` and configure the required database and Redis settings.

### Run the Application

```bash
uvicorn app.main:app --reload
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

*Note: Installation and execution instructions will be finalized as the application setup is implemented.*

## Development Roadmap

| Phase | Milestone |
|---|---|
| Phase 1 | Project Setup and Limit Order Book |
| Phase 2 | Matching Engine and Order Management |
| Phase 3 | Market Data Simulation |
| Phase 4 | FastAPI and Database Integration |
| Phase 5 | Redis and Asynchronous Processing |
| Phase 6 | Execution Algorithms |
| Phase 7 | Market Analytics and Performance Evaluation |
| Phase 8 | Testing, Docker and AWS Deployment |

## Project Goals

- Build a realistic limit order book simulation.
- Implement efficient order matching algorithms.
- Develop reliable Python backend services.
- Understand event-driven backend architecture.
- Evaluate algorithmic trading execution strategies.
- Apply software engineering and system design principles.

## Project Status

**Status:** Under Development

This project is intended for educational and engineering research purposes. It uses simulated market activity and is not connected to a live stock exchange or intended for actual financial trading.

## License

To be determined.