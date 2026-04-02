# 📊 UK Retail Sales Analysis

A beginner-friendly data analysis project that explores 6 months of UK retail sales data across 5 regions. Built with Python, pandas, and matplotlib.

---

## 🎯 Project Goals

- Identify which **regions** generate the most revenue
- Discover the **best-selling product categories**
- Visualise **monthly revenue trends**
- Compare performance across **sales representatives**

---

## 📁 Files

| File | Description |
|------|-------------|
| `project1_sales_data.csv` | Raw sales dataset (60 records, Jan–Jun 2024) |
| `project1_sales_analysis.py` | Main analysis script |
| `charts/` | Output folder for generated charts |

---

## 🛠️ Tools & Libraries

- **Python 3.x**
- **pandas** – data loading, cleaning, and aggregation
- **matplotlib** – chart generation

---

## ▶️ How to Run

1. Make sure Python is installed — download from [python.org](https://python.org)
2. Install the required libraries:
   ```bash
   pip install pandas matplotlib
   ```
3. Run the analysis script:
   ```bash
   python project1_sales_analysis.py
   ```
4. Charts will be saved in a `charts/` folder automatically.

---

## 📈 Key Findings

- **London** generated the highest total revenue over the 6-month period
- **Electronics** was the top-performing product category by revenue
- Revenue showed an **upward trend** from January to June 2024
- All 5 sales representatives performed within a similar range

---

## 📊 Charts Generated

1. `revenue_by_region.png` – Bar chart of total revenue per UK region
2. `revenue_by_category.png` – Pie chart of revenue share by product type
3. `monthly_revenue_trend.png` – Line chart showing month-by-month growth
4. `revenue_by_rep.png` – Horizontal bar chart comparing sales reps

---

## 💡 Skills Demonstrated

- Loading and exploring CSV data with **pandas**
- Grouping and aggregating data (`.groupby()`, `.sum()`)
- Creating multiple chart types with **matplotlib**
- Writing clean, well-commented Python code
- Drawing business insights from raw data

---

## 🔮 Future Improvements

- Add year-over-year comparison once more data is available
- Build an interactive dashboard using **Plotly** or **Streamlit**
- Add statistical analysis (correlation, forecasting)
