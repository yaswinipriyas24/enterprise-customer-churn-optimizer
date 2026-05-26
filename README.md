# Enterprise Customer Churn Optimizer & Revenue Protection Engine

[![Data Stack](https://img.shields.io/badge/Stack-Snowflake%20%7C%20Pandas%20%7C%20Seaborn%20%7C%20n8n%20%7C%20RAG-blue)](#)
[![Python](https://img.shields.io/badge/Python-3.10%2B-green)](https://www.python.org/)

An automated, enterprise-grade revenue protection platform that integrates cloud data warehousing, algorithmic customer health scoring, automated workflow orchestration, and Retrieval-Augmented Generation (RAG).

---

## 📖 Project Overview & Business Case

### The Problem
In modern subscription (SaaS) and transactional (E-commerce) businesses, reactive customer retention is costly. When account managers notice a high-value customer has left, it is often too late to win them back. Traditional business intelligence tools provide static dashboards that require manual viewing, leading to delayed action.

### The Solution
This Data Product automates the entire retention lifecycle:
1. **Ingestion:** Streams live transaction data from an enterprise cloud data warehouse (**Snowflake**).
2. **Analysis:** Runs an algorithmic pipeline using **Pandas** to calculate customer health metrics via **RFM (Recency, Frequency, Monetary) Modeling**.
3. **Visualization:** Generates high-impact risk exposure dashboards using **Matplotlib** and **Seaborn** for executive decision-making.
4. **Automation & GenAI:** Triggers an **n8n automation workflow** that intercepts high-value "at-risk" clients, retrieves corporate strategies using **RAG (Retrieval-Augmented Generation)**, and automatically drafts personalized win-back plans for account executives.

---

## 📊 The Dataset Architecture

Since transactional logs are highly sensitive, this project utilizes a custom-engineered **Synthetic Enterprise Transaction Log** (`sales_data.csv`) that models realistic consumer behaviors, purchase decay curves, and seasonal anomalies across a 12-month trailing matrix.

### Core Data Schema:
* `TransactionID`: Unique alphanumeric string identifying individual purchase events (e.g., `TX-10001`).
* `CustomerID`: Unique primary key representing individual client corporate profiles (e.g., `CUST-0024`).
* `TransactionDate`: High-precision timestamp mapping transaction events.
* `Amount`: Continuous float mapping gross purchase valuation. It explicitly tracks **negative values** to simulate real-world order cancellation, product returns, and corporate refunds.

---

## 🏗️ Technical Pipeline & Directory Layout

```text
enterprise-customer-churn-optimizer/
│
├── data/
│   ├── raw/                      # Snapshot transaction logs (Local Backup)
│   └── processed/                # Segmented outputs for validation
│
├── notebooks/
│   └── exploratory_analysis.ipynb # Sandbox for testing Matplotlib/Seaborn plots
│
├── src/
│   ├── __init__.py
│   ├── data_generator.py         # Simulates transactional behaviors & churn features
│   ├── snowflake_loader.py       # Pushes transactional tables securely into Snowflake
│   └── analytics_engine.py       # Core Pandas RFM logic & Snowflake SQL interface
│
├── automation/
│   ├── retention_playbook.txt    # Unstructured context/knowledge base for the RAG agent
│   └── n8n_workflow.json         # Exported production n8n blueprint schema
│
├── business_analytics_dashboard.png # Output production executive chart
├── requirements.txt              # Production dependency tracking
└── README.md                     # Project Master Blueprint
```
## 🛠️ Tech Stack
* Data Warehousing: Snowflake Cloud Data Platform (snowflake-connector-python)
* Data Engineering & Analytics: Python 3.10+, Pandas
* Data Visualization: Matplotlib, Seaborn
* Workflow Orchestration: n8n Automation Engine
* Generative AI Framework: n8n Advanced AI (Embeddings, Vector Store Tool, Window Buffer Memory)

## 📊 The Dataset Architecture
Since transactional logs are highly sensitive, this project utilizes a custom-engineered Synthetic Enterprise Transaction Log (sales_data.csv) that models realistic consumer behaviors, purchase decay curves, and seasonal anomalies across a 12-month trailing matrix.
### Core Data Schema:
* TransactionID: Unique alphanumeric string identifying individual purchase events (e.g., TX-10001).
* CustomerID: Unique primary key representing individual client corporate profiles (e.g., CUST-0024).
* TransactionDate: High-precision timestamp mapping transaction events.
* Amount: Continuous float mapping gross purchase valuation. It tracks negative values to simulate real-world order cancellations, returns, and refunds.


## 📁 Phase 1: Environment & Repository Infrastructure
* [ ] Initialize GitHub repository with standard .gitignore and requirements.txt.

* [ ] Install local workspace dependencies (pandas, snowflake-connector-python, seaborn, matplotlib).

* [ ] Verify local Python development environment virtual pathing.

## ❄️ Phase 2: Cloud Ingestion Pipeline (Snowflake Integration)
* [ ] Write src/data_generator.py to compile our 5,000 transaction foundation.

* [ ] Setup trial Snowflake instance and execute DDls to establish REVENUE_PROTECTION_DB.

* [ ] Develop src/snowflake_loader.py using write_pandas to push data up into the cloud tables.

* [ ] Run verification queries inside Snowflake Worksheets to validate data types and row counts.

## 📈 Phase 3: Algorithmic Analytics Engine (Pandas & Statistical Viz)
* [ ] Write src/analytics_engine.py to establish secure data streams out of Snowflake back into Pandas.
* [ ] Develop algorithmic feature engineering script calculating Recency, Frequency, and Monetary Value at the unique customer level.
* [ ] Apply thresholding functions to isolate and tag High Churn Risk (VIP) accounts.
* [ ] Build a multi-axis visualization dashboard (business_analytics_dashboard.png) using Seaborn Scatterplots and Matplotlib Bar charts to capture total financial exposure.
* [ ] Export clean target lists to data/processed/high_risk_alerts.csv.

## 🕸️ Phase 4: Workflow Automation & RAG Setup (n8n Integration)
* [ ] Initialize local or cloud-hosted instance of n8n orchestration platform.
* [ ] Establish active Snowflake connection nodes inside the visual editor canvas.
* [ ] Build an unstructured knowledge directory (automation/retention_playbook.txt) with manual company discount rules and policies.
* [ ] Wire up an In-Memory Vector Store node and connect an operational embedding engine (OpenAI/Ollama).
* [ ] Configure the centralized AI Advanced Tool Agent node with customized system operational prompts.
* [ ] Run end-to-end integration tests to verify the pipeline outputs automated Slack alerts or pre-drafted emails for customer success reps.
