import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

orders = pd.read_csv("orders_by_city.csv")
cities = pd.read_csv("cities.csv")
df = orders.merge(cities, on="city", how="left")          # add state, zone, lat, lon to every order
assert df.state.notna().all(), "some cities have no match in cities.csv"

# ---- city, state and zone tables ----
city = df.groupby(["city", "state", "zone", "lat", "lon"]).agg(
    orders=("order_id", "count"), customers=("customer_id", "nunique"), sales=("amount", "sum")).reset_index()
city["avg_order"] = (city.sales / city.orders).round(0)
city["share_pct"] = (city.sales / city.sales.sum() * 100).round(1)
city = city.sort_values("sales", ascending=False)
state = df.groupby("state").amount.sum().sort_values(ascending=False)
zone = (df.groupby("zone").amount.sum() / df.amount.sum() * 100).round(1).sort_values(ascending=False)
city.to_csv("city_summary.csv", index=False)

total = df.amount.sum()
top3 = city.head(3).share_pct.sum()
out = f"""Total sales: Rs {total:,}   Orders: {len(df)}   Cities: {len(city)}
Top 3 cities share of sales: {top3:.1f}%

TOP CITIES
{city[['city','state','orders','sales','avg_order','share_pct']].head(5).to_string(index=False)}

BOTTOM CITIES
{city[['city','state','orders','sales','avg_order','share_pct']].tail(4).to_string(index=False)}

SALES BY STATE (Rs)
{state.to_string()}

SALES SHARE BY ZONE (%)
{zone.to_string()}
"""
open("results.txt", "w").write(out); print(out)

# ---- Chart 1: bubble map (position = latitude/longitude, size = sales) ----
fig, ax = plt.subplots(figsize=(7, 8))
sc = ax.scatter(city.lon, city.lat, s=city.sales / 1500, c=city.avg_order, cmap="Greens", edgecolor="#064e3b", alpha=.85)
for r in city.itertuples(): ax.annotate(r.city, (r.lon, r.lat), xytext=(6, 6), textcoords="offset points", fontsize=9)
ax.set_title("Sales by city (bubble size = sales, colour = average order)", fontsize=11, loc="left", fontweight="bold")
ax.set_xlabel("Longitude"); ax.set_ylabel("Latitude"); ax.set_aspect("equal"); ax.spines[["top", "right"]].set_visible(False)
plt.colorbar(sc, label="Average order (Rs)", shrink=.6); plt.tight_layout(); plt.savefig("bubble-map.png", dpi=120); plt.close()

# ---- Chart 2: sales by state ----
fig, ax = plt.subplots(figsize=(8, 4.5)); (state / 1e5).plot.barh(ax=ax, color="#059669"); ax.invert_yaxis()
ax.set_title("Sales by state (Rs lakh)", loc="left", fontsize=13, fontweight="bold"); ax.set_ylabel(""); ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout(); plt.savefig("state-chart.png", dpi=120); plt.close()

# ---- Interactive map (needs internet to show the base map) ----
try:
    import folium
    m = folium.Map(location=[21, 79], zoom_start=5, tiles="OpenStreetMap")
    for r in city.itertuples():
        folium.CircleMarker([r.lat, r.lon], radius=max(5, r.sales / 60000), color="#064e3b", fill=True, fill_color="#059669", fill_opacity=.7,
                            tooltip=f"{r.city}: Rs {r.sales:,} ({r.share_pct}%), average order Rs {r.avg_order:,.0f}").add_to(m)
    m.save("interactive-map.html")
except ImportError:
    print("folium not installed: skipped interactive-map.html")
