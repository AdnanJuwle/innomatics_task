import pandas as pd
import re

def load_orders(filepath):
    print(f"Loading orders from {filepath}...")
    return pd.read_csv(filepath)

def load_users(filepath):
    print(f"Loading users from {filepath}...")
    return pd.read_json(filepath)

def load_restaurants_from_sql(filepath):
    print(f"Loading restaurants from {filepath}...")
    with open(filepath, 'r') as f:
        content = f.read()
    
    # Regex to extract values from INSERT statements
    # Pattern looks for: (id, 'name', 'cuisine', rating)
    # Adjust regex based on file content: INSERT INTO restaurants VALUES (1, 'Restaurant_1', 'Chinese', 4.8);
    pattern = r"\((?P<id>\d+),\s*'(?P<name>[^']+)',\s*'(?P<cuisine>[^']+)',\s*(?P<rating>[\d\.]+)\);"
    
    matches = re.findall(pattern, content)
    
    data = []
    for match in matches:
        data.append({
            'restaurant_id': int(match[0]),
            'restaurant_name': match[1],
            'cuisine': match[2],
            'rating': float(match[3])
        })
        
    return pd.DataFrame(data)

def main():
    orders_path = 'orders.csv'
    users_path = 'users.json'
    restaurants_path = 'restaurants.sql'
    output_path = 'final_food_delivery_dataset.csv'

    # 1. Load Data
    orders_df = load_orders(orders_path)
    users_df = load_users(users_path)
    restaurants_df = load_restaurants_from_sql(restaurants_path)
    
    print(f"Orders loaded: {orders_df.shape}")
    print(f"Users loaded: {users_df.shape}")
    print(f"Restaurants loaded: {restaurants_df.shape}")

    # 2. Merge Data
    # Join orders.user_id -> users.user_id
    print("Merging orders and users...")
    merged_df = pd.merge(orders_df, users_df, on='user_id', how='left')
    
    # Join orders.restaurant_id -> restaurants.restaurant_id
    print("Merging with restaurants...")
    # Note: orders.csv already has 'restaurant_name', but we should prioritize or rename if needed.
    # The requirement says "Order details, User information, Restaurant information".
    # Checking if restaurant_name exists in orders and matches or if we should use the one from SQL.
    # Usually master data (SQL) is the source of truth for restaurant details.
    # Let's see if there are colliding columns.
    
    merged_df = pd.merge(merged_df, restaurants_df, on='restaurant_id', how='left', suffixes=('', '_master'))
    
    # 3. Save Final Dataset
    print(f"Saving final dataset to {output_path}...")
    merged_df.to_csv(output_path, index=False)
    print("Done!")

if __name__ == "__main__":
    main()
