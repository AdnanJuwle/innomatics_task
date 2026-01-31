import pandas as pd

def analyze_food_delivery_data():
    """
    Analyzes the food delivery dataset to answer all analytical and numerical questions.
    """
    
    # Load the dataset
    print("Loading dataset...")
    try:
        df = pd.read_csv('final_food_delivery_dataset.csv')
    except FileNotFoundError:
        print("Error: 'final_food_delivery_dataset.csv' not found. Please run merge_data.py first.")
        return

    # Data Cleaning & Type Conversion
    df['order_date'] = pd.to_datetime(df['order_date'], format='%d-%m-%Y')
    
    print("\n" + "="*50)
    print("PART 1: ANALYTICAL QUESTIONS")
    print("="*50)

    # Q1
    gold_revenue_by_city = df[df['membership'] == 'Gold'].groupby('city')['total_amount'].sum()
    print(f"\n1. City with highest Gold revenue: {gold_revenue_by_city.idxmax()}")
    
    # Q2
    avg_order_value_cuisine = df.groupby('cuisine')['total_amount'].mean()
    print(f"2. Cuisine with highest AOV: {avg_order_value_cuisine.idxmax()}")

    # Q3
    user_lifetime_value = df.groupby('user_id')['total_amount'].sum()
    high_value_users_count = (user_lifetime_value > 1000).sum()
    print(f"3. Users with total orders > 1000: {high_value_users_count}")
    
    # Q4
    def get_rating_range(rating):
        if 3.0 <= rating <= 3.5: return "3.0 - 3.5"
        if 3.6 <= rating <= 4.0: return "3.6 - 4.0"
        if 4.1 <= rating <= 4.5: return "4.1 - 4.5"
        if 4.6 <= rating <= 5.0: return "4.6 - 5.0"
        return "Other"

    df['rating_range'] = df['rating'].apply(get_rating_range)
    revenue_by_rating = df.groupby('rating_range')['total_amount'].sum()
    print(f"4. Rating range with highest revenue: {revenue_by_rating.idxmax()}")
    
    # Q5
    gold_aov_by_city = df[df['membership'] == 'Gold'].groupby('city')['total_amount'].mean()
    print(f"5. City with highest AOV (Gold): {gold_aov_by_city.idxmax()}")
    
    # Q6
    restaurants_by_cuisine = df.groupby('cuisine')['restaurant_id'].nunique()
    print(f"6. Cuisine with fewest restaurants: {restaurants_by_cuisine.idxmin()}")
    
    # Q7
    total_orders = len(df)
    gold_orders = len(df[df['membership'] == 'Gold'])
    gold_percentage = (gold_orders / total_orders) * 100
    print(f"7. Percentage of Gold orders: {gold_percentage:.0f}%")
    
    # Q8
    rest_stats = df.groupby('restaurant_name').agg(
        avg_amount=('total_amount', 'mean'),
        count=('order_id', 'count')
    )
    niche_restaurants = rest_stats[rest_stats['count'] < 20]
    # We look for highest AOV among these
    if not niche_restaurants.empty:
        top_niche_restaurant = niche_restaurants['avg_amount'].idxmax()
        print(f"8. Highest AOV restaurant (<20 orders): {top_niche_restaurant}")
    else:
        print("8. No restaurants found with < 20 orders.")
    
    # Q9
    combo_revenue = df.groupby(['membership', 'cuisine'])['total_amount'].sum()
    print(f"9. Highest revenue combination: {combo_revenue.idxmax()}")
    
    # Q10
    df['quarter'] = df['order_date'].dt.quarter
    quarter_revenue = df.groupby('quarter')['total_amount'].sum()
    top_quarter = quarter_revenue.idxmax()
    quarter_map = {1: "Q1 (Jan-Mar)", 2: "Q2 (Apr-Jun)", 3: "Q3 (Jul-Sep)", 4: "Q4 (Oct-Dec)"}
    print(f"10. Quarter with highest revenue: {quarter_map.get(top_quarter)}")

    print("\n" + "="*50)
    print("PART 2: NUMERICAL QUESTIONS")
    print("="*50)
    
    # Num 1
    gold_orders_count = len(df[df['membership'] == 'Gold'])
    print(f"\n1. Total orders by Gold members: {gold_orders_count}")
    
    # Num 2
    hyd_revenue = df[df['city'] == 'Hyderabad']['total_amount'].sum()
    print(f"2. Total revenue from Hyderabad: {round(hyd_revenue)}")
    
    # Num 3
    distinct_users = df['user_id'].nunique()
    print(f"3. Distinct users who placed orders: {distinct_users}")
    
    # Num 4
    gold_aov = df[df['membership'] == 'Gold']['total_amount'].mean()
    print(f"4. AOV for Gold members: {gold_aov:.2f}")
    
    # Num 5
    high_rated_orders = len(df[df['rating'] >= 4.5])
    print(f"5. Orders for restaurants with rating >= 4.5: {high_rated_orders}")
    
    # Num 6
    # Top revenue city for Gold members was found in Part 1 Q1 (Chennai)
    top_gold_rev_city = gold_revenue_by_city.idxmax()
    top_city_gold_orders = len(df[(df['membership'] == 'Gold') & (df['city'] == top_gold_rev_city)])
    print(f"6. Orders in top Gold revenue city ({top_gold_rev_city}): {top_city_gold_orders}")

if __name__ == "__main__":
    analyze_food_delivery_data()
