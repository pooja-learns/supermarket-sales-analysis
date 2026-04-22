# Supermarket Sales Performance Analysis

## 📊 Project Overview
Analyzed supermarket sales data from Kaggle (Myanmar branches) to understand revenue, branch performance, product line strength, and customer satisfaction.  
Goal: Provide clear insights into sales trends and customer ratings using Python.

## 🛠️ Tech Stack
- Python (3.13)
- pandas (data loading and calculations)
- matplotlib (visualizations)

## 🔍 Steps Taken
1. Loaded `SuperMarket Analysis.csv` dataset using pandas.  
2. Calculated:
   - Total sales across all branches  
   - Sales by branch (Alex, Cairo, Giza)  
   - Sales by product line (Food & Beverages, Sports & Travel, etc.)  
   - Average customer rating  
3. Created visualizations:
   - Bar chart: Sales by Branch  
   - Horizontal bar chart: Sales by Product Line  
4. Exported summary file `branch_sales_summary.csv` with branch‑wise totals.

## 🚀 Key Insights
- Total sales ≈ **322,967** across all branches.  
- **Giza branch** slightly outperformed Alex and Cairo.  
- **Food & Beverages** and **Sports & Travel** are top‑earning product lines.  
- Average customer rating ≈ **7/10**, showing moderate satisfaction.

## 📂 Files in this Repository
- `sales_analysis.py` – Python script for analysis  
- `SuperMarket Analysis.csv` – dataset  
- `branch_sales_summary.csv` – exported summary file  
- Charts (PNG) – visualizations created with matplotlib  

## ▶️ How to Run
1. Install Python and required libraries:  
   ```bash
   python -m pip install pandas matplotlib
