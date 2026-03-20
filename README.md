# luxury-housing-sales-analysis
End-to-end real estate analytics pipeline using Python, MySQL, and Power BI
# 🏡 Luxury Housing Sales Analysis – Bengaluru

An end-to-end data analytics project that builds a real-world pipeline using **Python (ETL)**, **MySQL (Data Warehouse)**, and **Power BI (Dashboarding)** to analyze luxury housing sales in Bengaluru.

---

## 🚀 Project Overview

This project simulates an enterprise-grade analytics workflow:
- Clean and transform raw housing data using Python
- Load structured data into a SQL database
- Build interactive dashboards in Power BI for business insights

---

## 🎯 Business Objectives

- Identify high-performing micro-markets
- Analyze builder-wise revenue and sales trends
- Understand buyer behavior and preferences
- Evaluate the impact of amenities on sales
- Track quarterly real estate trends

---

## 🏗️ Architecture
Raw CSV Data
↓
Python (ETL: Cleaning + Feature Engineering)
↓
MySQL (Data Warehouse)
↓
Power BI (Interactive Dashboard)

---

## 🧹 ETL Pipeline (Python)

### Key Transformations
- Standardized column names (snake_case)
- Cleaned `ticket_price_cr` (removed encoding artifacts like `â‚¹9.82 Cr`)
- Converted price to numeric format for aggregation
- Normalized categorical fields (developer, micro_market, etc.)
- Handled missing values

### 📅 Time Field Correction
- Source column `Purchase_Quarter` contained dates (e.g., `2024-12-31`)
- Parsed into:
  - `purchase_date`
  - `purchase_quarter_label (YYYY-Qn)`
  - `quarter_number`
  - `purchase_year`

### 🔍 Data Validation
- Null checks on key fields
- Duplicate checks (`property_id`)
- Statistical validation (min/max/avg ticket price)

---

## 🗄️ Database Layer (MySQL)

- Cleaned data loaded into `housing_sales` table
- Secure credentials managed via environment variable:
LHSAB_DB_PASSWORD
- Validation queries used to verify:
- Row counts
- Revenue totals
- Date ranges

---

## 📊 Power BI Dashboard

### Report Pages

#### 1️⃣ Market Overview
- Total Sales, Revenue, Avg Ticket Price
- Quarterly Sales Trend
- Sales by Micro-Market

#### 2️⃣ Builder & Sales Performance
- Top builders by revenue
- Builder comparison (sales, revenue, avg price)

#### 3️⃣ Buyer & Amenity Insights
- Amenity Score vs Sales
- Buyer Type Distribution
- Possession Status analysis

> ⚠️ Note: Dataset contains only completed sales, so conversion metrics were excluded.

---

## 📸 Dashboard Preview

*(Add screenshots here after uploading)*

---

## 🛠️ Tech Stack

- **Python** (Pandas, NumPy)
- **MySQL**
- **SQLAlchemy**
- **Power BI**
- **DAX**

---

## 📂 Project Structure
- Validation queries used to verify:
- Row counts
- Revenue totals
- Date ranges

---

## 📊 Power BI Dashboard

### Report Pages

#### 1️⃣ Market Overview
- Total Sales, Revenue, Avg Ticket Price
- Quarterly Sales Trend
- Sales by Micro-Market

#### 2️⃣ Builder & Sales Performance
- Top builders by revenue
- Builder comparison (sales, revenue, avg price)

#### 3️⃣ Buyer & Amenity Insights
- Amenity Score vs Sales
- Buyer Type Distribution
- Possession Status analysis

> ⚠️ Note: Dataset contains only completed sales, so conversion metrics were excluded.

---

## 📸 Dashboard Preview

*(Add screenshots here after uploading)*

---

## 🛠️ Tech Stack

- **Python** (Pandas, NumPy)
- **MySQL**
- **SQLAlchemy**
- **Power BI**
- **DAX**

---

## 📂 Project Structure
Luxury_Housing_Sales_Analysis_Bengaluru/
│
├── data/
│ ├── raw/
│ └── cleaned/
│
├── src/
│ ├── cleaning/
│ ├── db/
│ └── config/
│
├── app/
├── run_pipeline.py
├── requirements.txt
└── README.md

---

## ⚙️ How to Run the Project

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<your-username>/luxury-housing-sales-analysis.git
cd luxury-housing-sales-analysis
