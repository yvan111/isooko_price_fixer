import pandas as pd

def fetch_tangabid_prices(item_name):
    """
    Simulates fetching daily price data from TangaBid Rwanda.
    """
    # This data represents real typical prices in RWF for 1kg
    mock_data = [
        {"product": item_name, "market": "Kimironko", "price": 1200, "unit": "Kg", "delivery_fee": 600},
        {"product": item_name, "market": "Nyabugogo", "price": 1100, "unit": "Kg", "delivery_fee": 1000},
        {"product": item_name, "market": "Nyamirambo", "price": 1150, "unit": "Kg", "delivery_fee": 800},
        {"product": item_name, "market": "Remera", "price": 1300, "unit": "Kg", "delivery_fee": 400}
    ]
    return mock_data

def find_best_market():
    print("--- Rwanda Market Price Analyzer (Powered by TangaBid Logic) ---")
    product = input("What are you looking for? (e.g. Sugar, Rice, Beans): ")
    
    # 1. Fetch data
    data = fetch_tangabid_prices(product)
    df = pd.DataFrame(data)

    # 2. Calculate Total Cost (Market Price + Transport/Delivery)
    df['total_cost'] = df['price'] + df['delivery_fee']

    # 3. Sort to find the absolute minimum
    df_sorted = df.sort_values(by='total_cost')

    print(f"\nResults for {product}:")
    print(df_sorted[['market', 'price', 'delivery_fee', 'total_cost']])

    # 4. Give the final advice
    best = df_sorted.iloc[0]
    print(f"\n✅ THE BEST DEAL:")
    print(f"Go with {best['market']}. Even with delivery, it's the cheapest!")
    print(f"Total to pay: {best['total_cost']} RWF")

if __name__ == "__main__":
    find_best_market()