# Sales Analytics Dashboard
Interactive Streamlit dashboard for sales KPIs, monthly trends, regional/category/product analysis, filters and CSV export.

## Dataset
`data/sales_data.csv` contains 500 synthetic demonstration orders generated with a fixed random seed. It is not real company data. Fields include date, region, category, product, quantity, price, discount, revenue, cost and profit.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```
Open the local URL shown by Streamlit (normally http://localhost:8501).

## SQL practice
See `sql/analysis_queries.sql`. Import the CSV into SQLite or another database as `sales_data`.

## Structure
- `app.py`: dashboard
- `data/`: synthetic CSV
- `sql/`: analysis queries

## Limitations
Synthetic data is for demonstration only. Replace it with properly licensed real data before making claims about real business performance.
