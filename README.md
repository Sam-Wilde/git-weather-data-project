# End-to-End Weather Data Pipeline

A professional data engineering pipeline that automates the extraction, transformation, and visualization of weather data. This project demonstrates a containerized architecture using modern data stack tools.

## 🚀 Project Overview
This pipeline pulls real-time weather data from an API, processes it through a medallion-style architecture, and serves it for analytics.

- **Orchestration:** Apache Airflow schedules and manages the workflow.
- **Transformation:** dbt (data build tool) handles SQL transformations and data modeling.
- **Database:** PostgreSQL stores both raw and refined data.
- **Containerization:** The entire stack is orchestrated using Docker Compose.
- **Visualization:** Apache Superset provides the reporting dashboard.

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Workflow Management:** Apache Airflow
- **Transformation Layer:** dbt
- **Database:** PostgreSQL
- **Infrastructure:** Docker & Docker Compose
- **BI Tool:** Apache Superset

## 📂 Repository Structure
- `/dags`: Airflow DAGs for ETL orchestration.
- `/dbt`: dbt models for data cleaning and transformation.
- `/docker`: Configuration files for containerized services.
- `/scripts`: Python scripts for API interaction and database ingestion.

## ⚙️ Setup Instructions
1. **Clone the repo:**
   ```bash
   git clone [https://github.com/Sam-Wilde/git-weather-data-project.git](https://github.com/Sam-Wilde/git-weather-data-project.git)

2.Configure Environment:

Create a .env file with your API keys and DB credentials (see .env.example).

3.Launch Stack:

    docker-compose up -d