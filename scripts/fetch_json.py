import requests
import json
import time 
api_key = "EM6CBVVAG7NKWNV7"

# List of symbols to fetch
symbols = ["AAPL", "MSFT", "GOOGL", "AMZN", "META", 
           "TSLA", "NVDA", "JPM", "BAC", "XOM"]

company_data = []

for symbol in symbols:
    url = f"https://www.alphavantage.co/query?function=OVERVIEW&symbol={symbol}&apikey={api_key}"
    response = requests.get(url)
    data = response.json()
    
    if "Symbol" in data:
        company_data.append({
            "symbol": data.get("Symbol"),
            "company": data.get("Name"),
            "sector": data.get("Sector"),
            "country": data.get("Country"),
            "employees": data.get("FullTimeEmployees"),
            "market_cap": data.get("MarketCapitalization"),
            "pe_ratio": data.get("PERatio"),
            "dividend_yield": data.get("DividendYield")
        })
        print(f"✅ Fetched {symbol}")
        time.sleep(15)  # wait 15 seconds between each request
    else:
        print(f"⚠️ Skipped {symbol}")

# Save to landing as JSON
with open("data/landing/company_info.json", "w") as f:
    json.dump(company_data, f, indent=4)

print(f"\n✅ Saved {len(company_data)} companies to landing!")
