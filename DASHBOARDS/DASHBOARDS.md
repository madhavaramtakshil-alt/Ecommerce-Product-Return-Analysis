# Dashboard Documentation

Project: E-commerce Product Return Analysis
Data: sample dataset, 5,000 orders from January to December 2025 (simulated, see README).

There are two sets of dashboard images:

- `outputs/` : charts made by the Python code in this repo (`python run_all.py`)
- `docs/screenshots/` : Power BI-style report pages drawn from the same data. These are
  layout mock-ups, not exports from Power BI Desktop. To make real screenshots, import
  `data/ecommerce_returns_sample.csv` into Power BI Desktop and rebuild the six pages below.

An interactive version is in `dashboards/returns_dashboards.html` (open it in a browser).

---

## Page 1 - Overview
![Overview](../outputs/dashboard_1_overview.png)
![Power BI page 1](screenshots/powerbi_page1.png)

KPIs: 5,000 orders, 882 returned, return rate 17.6%, refund value Rs 63.26 lakh.
Fashion has the highest return rate (29.7%) and Books the lowest (4.0%).
Returns rise from October to January.

## Page 2 - Return reasons
![Reasons](../outputs/dashboard_2_reasons.png)
![Power BI page 2](screenshots/powerbi_page2.png)

"Size / fit issue" is the top reason (212 returns), followed by
"Not as described" (165) and "Damaged product" (160).
The category vs reason matrix shows size problems come mostly from Fashion and Footwear.

## Page 3 - Customer and price
![Customer and price](../outputs/dashboard_3_customer_price.png)
![Power BI page 3](screenshots/powerbi_page3.png)

Age group 18-24 returns most (21.6%) and 45+ least (9.2%).
Cash on delivery has the highest return rate (23.5%) and UPI the lowest (13.3%).
Very cheap items (under Rs 500) are rarely returned (5.8%).

## Page 4 - Brands and seasonality
![Brands and seasonality](../outputs/dashboard_4_brands_seasonality.png)
![Power BI page 4](screenshots/powerbi_page4.png)

Return rate differs a lot between brands: Urbano is highest (31.6%)
and PageTurn is lowest (4.0%).

## Page 5 - Future forecasting
![Forecast](../outputs/forecast.png)
![Power BI page 5](screenshots/powerbi_page5.png)

Forecast for January to June 2026 uses the seasonal-naive method (each month is forecast from the same month of 2025)
with a 95% interval. Forecast return rates: 20.9, 15.4, 16.1, 14.6, 16.9, 14.8 (%).
About 411 returns are expected if order volume stays at the 2025 level.

## Page 6 - Predictive analysis
![Predictive](../outputs/predictive.png)
![Power BI page 6](screenshots/powerbi_page6.png)

A logistic regression model predicts whether an order will be returned.
AUC 0.7, accuracy 78.8%, recall 31.7%, precision 38.0% on the 25% test set.
Key influencers (times the average return rate): category is Fashion 1.69x, payment_method is COD 1.33x, age_group is 18-24 1.22x.
The model is modest: it shows the main drivers but does not catch every return.
