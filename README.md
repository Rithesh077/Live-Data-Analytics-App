# Live Data Analytics App

An end-to-end data pipeline that performs ETL on a large-scale job market dataset and visualizes the results in a deployed, interactive dashboard. This project serves as a proof-of-concept for a more dynamic, user-driven analytics platform.

## Live Demo

**[View the live deployed application here]:https://live-data-analytics-app.netlify.app/**

---

## Project Overview

This project demonstrates a complete, professional data workflow. It ingests a raw 1.62GB CSV of job market data, performs a robust cleaning and feature engineering process using a Python script, and visualizes the final, cleaned data in an interactive Microsoft Power BI report. The final report is embedded in a responsive webpage and deployed globally via Netlify.

---

## Technical Stack

- **Data Engineering (Backend):**

  - **Language:** Python
  - **Libraries:** Pandas, NumPy
  - **Environment:** Kaggle Notebooks for initial exploration and debugging.

- **Business Intelligence:**

  - **Platform:** Microsoft Power BI (Desktop & Service)

- **Deployment (Frontend):**
  - **Markup/Styling:** HTML, CSS
  - **Hosting:** Netlify

---

## How to Run Locally

1.  **Prerequisites:**

    - Python 3.8+
    - Pandas and NumPy libraries (`pip install pandas numpy`)

2.  **Data Setup:**

    - Due to its size, the raw 1.62GB dataset is **not** included in this repository.
    - Download the "Job Description Dataset" from [this Kaggle page](https://www.kaggle.com/datasets/ravindrasinghrana/job-description-dataset).
    - Inside the `backend/data/` directory, create a new folder named `raw`.
    - Place the `job_descriptions.csv` file inside the `backend/data/raw/` directory.

3.  **Execute the ETL Script:**
    - Navigate to the repository's root directory in your terminal.
    - Run the script: `python backend/app.py`
    - The clean output, `request_ux_companies.csv`, will be saved in the `backend/data/processed/` directory.
    - The output file shows a new column which has top 20 companies hiring for UI/UX designers which can also be observed in the dashboard.

---

## Future Enhancements

This project is the foundation for a more advanced, user-driven application. The planned future enhancements include:

- [ ] **Dynamic Data Ingestion:** Develop a REST API using **FastAPI** to allow users to upload their own CSV files for automated cleaning and analysis.
- [ ] **Native Frontend Charting:** Replace the Power BI embed with a native web charting library (e.g., **Chart.js** or **D3.js**) to improve performance and allow for greater customization of the user interface.
- [ ] **Automated & Scalable ETL:** Containerize the Python ETL script using **Docker** and schedule it to run on a cloud-based workflow orchestrator (e.g., Airflow or Prefect) for automated data processing.
