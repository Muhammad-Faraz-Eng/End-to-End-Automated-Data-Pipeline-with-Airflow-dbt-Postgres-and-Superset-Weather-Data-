# 🚀 Automated Modern Data Pipeline using Docker, Airflow, dbt & Postgres

This project demonstrates a **complete end-to-end Data Engineering pipeline** fully containerized with Docker — integrating **Apache Airflow 3.0**, **dbt (Data Build Tool)**, **Postgres**, and **Python** to implement an automated ELT workflow.

## 📌 Tech Stack

| Component | Purpose |
|-----------|-----------|
| **Docker & Docker Compose** | Containerization & environment setup |
| **Apache Airflow 3.0** | Orchestration & scheduling |
| **Python** | API ingestion + ETL scripts |
| **Weatherstack API** | Real-time weather data |
| **PostgreSQL 16** | Data warehouse storage |
| **dbt (Postgres Adapter)** | Transformations, modeling & analytics |
| **psycopg2** | Python → Postgres connectivity |

---

## 🎯 Project Workflow

The pipeline performs:

1. **Extract** → API request to Weatherstack for weather data
2. **Load** → Load raw JSON response into Postgres using `psycopg2`
3. **Transform (ELT)** → dbt models create staging & dimensional tables
4. **Orchestrate** → Airflow schedules and monitors the workflow end-to-end

---

## 🧩 Architecture Diagram

API → Airflow → Python ETL → Postgres → dbt Transformations → Analytics Tables



---

## 🧱 Project Features

✅ Containerized setup for **Airflow + dbt + Postgres**  
✅ Modular ELT pipeline with clear layer separation  
✅ Automated scheduled runs every X minutes  
✅ dbt models for **staging, core, marts**  
✅ Includes dependencies between Airflow DAGs  
✅ Production-ready project structure  

---

## 📂 Project Structure

📦 data-pipeline-docker-airflow-dbt-postgres
│
├── airflow
│ ├── dags/
│ ├── requirements.txt
│ └── docker-compose.yml
│
├── dbt/
│ └── my_project/
│ ├── models/
│ ├── profiles.yml
│ └── dbt_project.yml
│
├── postgres/
│ └── init.sql
│
└── api_request/
└── weather_api.py



🔥 Airflow DAGs Included

| DAG                     | Purpose                                     |
| ----------------------- | ------------------------------------------- |
| `weather_api_ingestion` | Fetch & load weather API data into Postgres |
| `weather_dbt_transform` | Run dbt models for analytics transformation |
| **Orchestration DAG**   | Upstream + downstream DAG dependencies      |


📊 dbt Models Overview

| Model Layer | Description                       |
| ----------- | --------------------------------- |
| **staging** | Clean & standardize raw data      |
| **core**    | Business logic transformations    |
| **marts**   | Analytics-ready data for insights |


🧠 Learning Outcomes

After completing this project, you will learn:

✔ How to build a modern ELT data pipeline
✔ Running Airflow DAGs inside Docker
✔ Using dbt for transformations & testing
✔ Scheduling pipelines and managing dependencies
✔ Working with Postgres using Python & psycopg2