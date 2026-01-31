# Food Delivery Data Analysis

## Project Overview
This project involves analyzing a food delivery dataset to extract business insights regarding customer behavior, restaurant performance, and revenue trends. The project demonstrates data engineering skills by merging multiple disparate data sources (CSV, JSON, SQL) into a single unified dataset, followed by exploratory data analysis using Python and Pandas.

## Files Structure

### Source Data
- **orders.csv**: Contains transactional data including order ID, user ID, restaurant ID, order valua, and date.
- **users.json**: A JSON file containing user demographic details such as name, city, and membership status.
- **restaurants.sql**: A SQL dump file containing restaurant metadata including name, cuisine type, and average rating.

### Scripts
- **merge_data.py**: A Python script responsible for Loading, cleaning, and merging the three source files into a comprehensive dataset.
- **analyze_data.py**: A Python script that performs data analysis on the merged dataset to answer specific business questions.

### Output
- **final_food_delivery_dataset.csv**: The final cleaned and joined dataset used for analysis.

## Methodology

### 1. Data Integration (merge_data.py)
The first challenge was to combine data from three different formats.
- **CSV Loading**: The orders data was loaded directly using Pandas.
- **JSON Parsing**: The user data was essentially a list of dictionaries, readily parsed by Pandas.
- **SQL Parsing**: The restaurant data was provided as a `.sql` file containing `INSERT INTO` statements. Instead of setting up a local database instance which would complicate the replication of this project, I implemented a regex-based parser to extract the `restaurant_id`, `name`, `cuisine`, and `rating` directly from the SQL text. This makes the script portable and standalone.

Once loaded, the datasets were merged using Pandas:
1.  **Left Join (Orders + Users)**: Merged on `user_id` to attach user demographics to every order.
2.  **Left Join (+ Restaurants)**: Merged on `restaurant_id` to attach restaurant details to the orders. A Left Join was chosen to ensure no order data was lost even if metadata was missing (though in this clean dataset, coverage was complete).

### 2. Data Analysis (analyze_data.py)
The analysis script loads the final CSV and performs specific aggregations to answer business questions.
- **Date Handling**: Converted date strings to datetime objects to facilitate quarterly analysis.
- **Segmentation**: Grouped data by City, Membership (Gold/Regular), and Cuisine to calculate specialized metrics like Average Order Value (AOV) and Total Revenue.
- **Binning**: Created custom bins for restaurant ratings (e.g., 4.6-5.0) to analyze performance across different quality tiers.

## How to Run

1.  **Merge Data**:
    Run the merger script to generate the final dataset.
    ```bash
    python3 merge_data.py
    ```

2.  **Run Analysis**:
    Run the analysis script to see the insights printed to the console.
    ```bash
    python3 analyze_data.py
    ```

## Technical Decisions
- **Regex for SQL**: Parsing the SQL file with regex was a deliberate choice to reduce dependencies. For a file of this size (small metadata), regex is significantly faster and simpler than establishing a database connection.
- **Pandas**: Chosen for its efficient in-memory processing capabilities, suitable for datasets of this scale (10,000+ records).
- **Modular Design**: Separating the ETL (Extract, Transform, Load) logic in `merge_data.py` from the analytical logic in `analyze_data.py` ensures the code is maintainable and adheres to the separation of concerns principle.
