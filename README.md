# Geographic analysis

## What I did
Analysed 3,000 sample orders across 12 Indian cities. I joined the orders with a city table (state, zone, latitude, longitude) in pandas, calculated sales, orders, average order and share by city, state and zone, and made a bubble map, a state chart and an interactive map. I wrote an executive summary with the answer first (BLUF).

## Files
- `orders_by_city.csv`, `cities.csv` the data (sample)
- `analysis.py` the code, `results.txt` and `city_summary.csv` the outputs
- `bubble-map.png`, `state-chart.png`, `interactive-map.html` the maps and chart
- `executive-summary.md` the summary for decision makers
- `screenshots/` my screenshots

## How to run
`pip install -r requirements.txt` then `python analysis.py`. Open `interactive-map.html` in a browser with internet.

## Choices I made
(explain in your own words: why a bubble map, why share of sales and average order, why the summary starts with the top 3 cities)

## One thing I would do differently
(write one thing in your own words)
