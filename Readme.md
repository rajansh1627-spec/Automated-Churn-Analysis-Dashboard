# Churn Analysis Dashboard: Python & Power BI Integration

## 📌 Project Overview
This project provides a deep dive into customer retention and revenue loss through a **Churn Analysis Dashboard**. The project follows a modern data engineering and analytics workflow: using **Python** for automated data cleaning and transformation, followed by **Power BI** for high-level data visualization and insight generation.

## 🛠️ Tech Stack
* **Data Processing:** Python (Pandas, NumPy)
* **Visualization:** Power BI
* **Data Source:** CSV / Excel
* **Environment:** Jupyter Notebook / VS Code

---

## 🚀 Workflow & Implementation

### 1. Python Data Automation
Before importing into Power BI, the raw data was processed using a Python script to ensure data integrity and reduce manual work:
* **Data Cleaning:** Handled missing values and removed duplicates.
* **Feature Engineering:** Calculated Churn Rates and formatted currency/date columns.
* **Automation:** Created a reusable script to process new datasets instantly, ensuring the dashboard stays up-to-date.

### 2. Power BI Visualization
The processed data was modeled and visualized to track four main KPIs:
* **Total Revenue:** $22.91M
* **Total Customers:** 10K
* **Average Satisfaction:** 3.27 / 5.0
* **Churned Customers:** 6K

---

## 📊 Dashboard Insights

### 🌍 Geographic Performance
* **Canada** has the highest customer base (2.3K) and leads in revenue ($5.2M).
* **India** and **Australia** show the highest churn rates at **61.6%** and **61.3%**, indicating a need for localized retention strategies.

### 📦 Product & Revenue Trends
* **Electronics** and **Home** categories are the primary revenue drivers, contributing over **$13M** combined.
* **Yearly Revenue** remained steady between 2020 and 2024, but a sharp drop is projected for 2025 based on current churn data.

### 👤 Customer Demographics
* **Churn by Gender:** Male customers exhibit a higher churn count (3.1K) compared to Female customers (2.0K).
* **Satisfaction:** An average satisfaction score of **3.27** suggests room for improvement in customer service and product quality.

---

## 📈 How to Use
1.  **Run the Python Script:** Load your raw data into the `data_cleaning.py` script to generate the cleaned CSV.
2.  **Open Power BI:** Open the `.pbix` file.
3.  **Refresh Data:** Click 'Refresh' to sync the dashboard with the latest cleaned data.
4.  **Filter:** Use the Slicers (Gender, Year, Country) to drill down into specific data segments.

---

## 📝 Conclusion
By combining Python's automation power with Power BI's interactive visuals, this project identifies critical "at-risk" regions and categories. The high churn rate in the Asian and Australian markets is the most significant finding, requiring immediate marketing or service intervention.