# 📊 Sales Intelligence System

A **real-world, end-to-end data analytics application** built with Python.  
This project demonstrates how raw business data can be transformed into
clean insights, reports, and visualizations using professional software
engineering practices.

---

## 🚀 Features

- 📂 Reads raw sales data from CSV files
- 🧹 Cleans and validates missing or inconsistent data
- 📈 Performs revenue analysis by region and product
- 📊 Generates visual reports (bar charts & distributions)
- 💾 Exports analysis results to CSV files
- 🧠 Modular, object-oriented design
- 🪵 Logging for traceability and debugging
- 🖥️ Interactive CLI menu for user control

---

## 🏗️ Project Structure

```text
sales-intelligence-system/
│
├── data/
│   └── sales_data.csv
│
├── analysis/
│   ├── data_loader.py
│   ├── data_cleaner.py
│   └── data_analyzer.py
│
├── visualization/
│   └── plots.py
│
├── config/
│   └── config.py
│
├── outputs/
│   ├── revenue_by_region.csv
│   ├── revenue_by_product.csv
│   ├── revenue_by_region.png
│   └── revenue_distribution.png
│
├── logs/
│   └── app.log
│
├── main.py
├── requirements.txt
└── README.md
