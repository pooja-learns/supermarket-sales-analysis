Project Title: Supermarket Sales Performance Analysis

Dataset:
Supermarket Sales Dataset from Kaggle (Myanmar supermarket branches).​

Goal (in simple words):
Find out how much money the supermarket makes, which branches earn more, which product lines are strongest, and how happy customers are, using Python.

Steps Done:

Loaded the SuperMarket Analysis.csv dataset using pandas.

Calculated:

Total sales across all branches.

Sales by each branch (Alex, Cairo, Giza).

Sales by each product line (Food and beverages, Sports and travel, etc.).

Average customer rating.

Created charts using matplotlib:

Bar chart: Sales by Branch.

Horizontal bar chart: Sales by Product Line.

Exported a summary file branch_sales_summary.csv with branch-wise total sales.

Key Insights:

Total sales in the dataset are about 322,967 (all branches combined).

Giza branch has slightly higher total sales than Alex and Cairo.

Food and beverages and Sports and travel are among the top-earning product lines.

Average customer rating is around 7 out of 10, showing moderate satisfaction.

Tech Stack:

Python (3.13)

pandas (data loading and calculations)​

matplotlib (visualizations)

How to Run:

Install Python and required libraries:

python -m pip install pandas matplotlib

Place SuperMarket Analysis.csv and sales_analysis.py in the same folder.

In Command Prompt:

cd into the project folder.

Run: python sales_analysis.py.