# 🏡 Luxury Housing Sales Analysis — Bangalore

An end-to-end **Data Analytics & Business Intelligence Project** analyzing luxury housing trends in Bangalore 🏙️.  
This project integrates **Python, MySQL, and Power BI** to deliver real estate insights — from data cleaning to interactive dashboards.

---

## 📘 Project Overview

This project explores the **Luxury Housing Market in Bangalore**, identifying booking trends, buyer demographics, and builder performance.  
The workflow combines **data cleaning (Python)** → **database management (MySQL)** → **visualization (Power BI)**.

---

## 🧠 Key Objectives

- Analyze **booking performance and buyer types**
- Identify **top-performing builders and micro-markets**
- Measure **amenity impact** on booking success
- Visualize **market and geographical trends**
- Derive **insightful KPIs** for decision-making

---

## 🧩 Tech Stack

| Category | Tools / Libraries |
|-----------|-------------------|
| **Programming** | Python (Pandas, NumPy, Matplotlib, Seaborn) |
| **Database** | MySQL |
| **Visualization** | Power BI |
| **IDE** | Visual Studio Code |
| **File Formats** | CSV, PDF, PNG |
| **Environment** | venv (Virtual Environment) |

---

## 🗂️ Folder Structure

📁 LUXURY_HOUSE_SALES_ANALYSIS/
│
├── Dataset/
│ ├── Luxury_Housing_Bangalore.csv
│ ├── Luxury_Housing_Bangalore_Cleaned_Data.csv
│
├── venv/ → Python Virtual Environment
│
├── Load_Sql.py → Script to connect & load SQL data
├── luxury_house_database.csv → Cleaned dataset for SQL import
├── PowerBi_Dashboard.png → Final Power BI dashboard
├── Luxury_house_Insights.pdf → Insight report
├── requirements.txt → Dependencies list
└── README.md → Project documentation

yaml
Copy code

---

## ⚙️ Setup & Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/Luxury_House_Sales_Analysis.git
cd Luxury_House_Sales_Analysis
2️⃣ Create Virtual Environment
bash
Copy code
python -m venv venv
venv\Scripts\activate     # On Windows
source venv/bin/activate  # On Mac/Linux
3️⃣ Install Dependencies
bash
Copy code
pip install -r requirements.txt
4️⃣ Connect MySQL Database
Edit Load_Sql.py:

python
Copy code
import mysql.connector

conn = mysql.connector.connect(
    host="server",
    user="root",
    password="Own Password",
    port=1611,
    database="luxury_housing_db"
)
print("✅ Connected Successfully")
Run the script to load your dataset into MySQL:

bash
Copy code
python Load_Sql.py
📊 Power BI Dashboard
File: PowerBi_Dashboard.png

🖼️ Dashboard Sections
📈 Market Trends — Quarterly booking trends by micro-market

🏗️ Builder Performance — Total & average ticket sales by builder

🧮 Booking Conversion — Booking success rate by micro-market

🏘️ Configuration Demand — Popular housing types (3BHK, 4BHK, 5BHK+)

🌍 Geographical Insights — Map of housing project concentrations

🧭 Slicers — Dynamic filtering by Micro-Market

🧮 DAX Measures Used
Measure Name	Formula
Total Revenue (Cr)	SUM('luxury_housing'[Ticket_Price_Cr])
Average Ticket Size	AVERAGE('luxury_housing'[Ticket_Price_Cr])
Total Bookings	COUNT('luxury_housing'[Booking_Status])
Booking Conversion Rate (%)	DIVIDE([Total_Booked], COUNTROWS('luxury_housing'), 0)
Revenue by Builder	SUMX(VALUES('luxury_housing'[Developer_Name]), [Total_Revenue])
Project Count	DISTINCTCOUNT('luxury_housing'[Project_ID])

💡 Insights Derived
#	Insight	Description
🏠 1. Configuration Preference	5BHK units dominate, making up 33.5% of total bookings — showing strong demand for ultra-luxury homes.	
🏗️ 2. Top Developer	Embassy Group leads with an average ticket price of ₹9.99 Cr, defining the premium segment.	
📈 3. Booking Performance	A total of 47,182 bookings (66.7%) indicate high buyer engagement.	
🌍 4. Buyer Demographics	NRI buyers form 49.9% (35,336 transactions), showing strong overseas confidence.	
🏙️ 5. Market Trends	Micro-markets like Bannerghatta Road and Indiranagar show consistent quarterly growth.	

📘 Documentation Summary
Section	Description
Data Cleaning	Removing duplicates, nulls, and standardizing data types
SQL Integration	MySQL connection setup and table creation
Visualization	Interactive dashboard using Power BI
Insights	Business intelligence findings for decision-making

🧾 Project Outcome
✅ Built a complete analytics pipeline: Python → SQL → Power BI
✅ Designed an interactive dashboard highlighting booking, builder, and buyer trends
✅ Delivered data-driven insights for the luxury real estate sector

🚀 Future Enhancements
🔄 Automate Power BI refresh from MySQL

📈 Add predictive analytics using Python ML models

📬 Automate report exports to PDF

📸 Dashboard Preview

👨‍💻 Author
SEENIVASAN D
📧 seenivasandgl2020@gmail.com
📍 Bangalore, India

“Turning raw data into real insights — one dashboard at a time.” 💼

🏁 License
This project is licensed under the MIT License — feel free to fork, modify, and share.

⭐ If you like this project, please give it a star on GitHub! ⭐
yaml
Copy code








