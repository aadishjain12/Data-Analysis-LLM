"""
Synthetic Enterprise Customer Data Generator
Creates realistic datasets for agent testing
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random


def generate_enterprise_customer_data(num_rows: int = 500, seed: int = 42) -> pd.DataFrame:
    """
    Generate synthetic enterprise customer dataset
    
    Includes:
    - Customer demographics (segment, industry, location)
    - Financial metrics (ARR, MRR, revenue, costs)
    - Health indicators (NPS, churn risk, support tickets)
    - Time series data (signup date, last activity, renewal date)
    """
    
    np.random.seed(seed)
    random.seed(seed)
    
    # Segments and industries
    segments = ["Enterprise", "Mid-Market", "SMB"]
    industries = ["Banking", "Healthcare", "Retail", "Tech", "Manufacturing", "Finance", "Insurance"]
    regions = ["EMEA", "APAC", "AMERICAS", "LATAM"]
    churn_risk_levels = ["Low", "Medium", "High"]
    
    # Generate dates
    start_date = datetime(2022, 1, 1)
    dates = [start_date + timedelta(days=random.randint(0, 730)) for _ in range(num_rows)]
    
    data = {
        "customer_id": [f"CUST-{str(i).zfill(6)}" for i in range(1, num_rows + 1)],
        "company_name": [f"Company-{i}" for i in range(1, num_rows + 1)],
        "segment": np.random.choice(segments, num_rows, p=[0.3, 0.4, 0.3]),
        "industry": np.random.choice(industries, num_rows),
        "region": np.random.choice(regions, num_rows),
        "arr": np.random.exponential(50000, num_rows) + 10000,  # Annual Recurring Revenue
        "mrr": None,  # Will calculate
        "monthly_support_tickets": np.random.poisson(5, num_rows),
        "nps_score": np.random.normal(45, 25, num_rows).clip(0, 100),
        "churn_risk": np.random.choice(churn_risk_levels, num_rows, p=[0.6, 0.3, 0.1]),
        "product_adoption_score": np.random.uniform(0, 100, num_rows),
        "renewal_date": [start_date + timedelta(days=random.randint(30, 400)) for _ in range(num_rows)],
        "last_activity_days_ago": np.random.poisson(15, num_rows),
        "feature_usage_rate": np.random.uniform(10, 100, num_rows),
        "contract_value": None,  # Will calculate
        "support_satisfaction": np.random.normal(75, 15, num_rows).clip(0, 100),
        "signup_date": dates,
        "customer_health_score": None,  # Will calculate
    }
    
    df = pd.DataFrame(data)
    
    # Calculate derived fields
    df["mrr"] = df["arr"] / 12
    df["contract_value"] = df["arr"] * np.random.uniform(1, 3, num_rows)  # Multi-year contracts
    
    # Health score: composite of NPS, adoption, ticket volume
    df["customer_health_score"] = (
        (df["nps_score"] / 100 * 0.4) +
        (df["product_adoption_score"] / 100 * 0.35) +
        (1 - (df["monthly_support_tickets"] / 20).clip(0, 1) * 0.25) * 100
    ).clip(0, 100)
    
    # Add some correlations (churn risk correlated with low health)
    for idx in df.index:
        if df.loc[idx, "customer_health_score"] < 40:
            df.loc[idx, "churn_risk"] = random.choice(["High", "Medium"])
        elif df.loc[idx, "customer_health_score"] > 75:
            df.loc[idx, "churn_risk"] = "Low"
    
    # Round financial columns
    df["arr"] = df["arr"].round(2)
    df["mrr"] = df["mrr"].round(2)
    df["contract_value"] = df["contract_value"].round(2)
    df["nps_score"] = df["nps_score"].round(1)
    df["support_satisfaction"] = df["support_satisfaction"].round(1)
    df["customer_health_score"] = df["customer_health_score"].round(1)
    df["product_adoption_score"] = df["product_adoption_score"].round(1)
    df["feature_usage_rate"] = df["feature_usage_rate"].round(1)
    
    # Reorder columns
    column_order = [
        "customer_id", "company_name", "segment", "industry", "region",
        "arr", "mrr", "contract_value", "renewal_date", "signup_date",
        "monthly_support_tickets", "nps_score", "churn_risk",
        "product_adoption_score", "customer_health_score", "feature_usage_rate",
        "support_satisfaction", "last_activity_days_ago"
    ]
    
    df = df[column_order]
    
    return df


def generate_test_questions() -> dict:
    """Generate test questions for agent evaluation"""
    
    questions = {
        "simple": [
            "How many customers do we have in total?",
            "What is the average ARR per customer?",
            "Which segment has the most customers?",
        ],
        "medium": [
            "What is the churn rate for Enterprise customers?",
            "Which region has the highest total ARR?",
            "What is the average NPS score by segment?",
            "How many customers have high churn risk?",
        ],
        "complex": [
            "Identify the top 5 at-risk Enterprise accounts (low health score, high support tickets). What is their total ARR?",
            "What is the revenue concentration? (Top 10% of customers contribute how much to total ARR?)",
            "Which industries are most profitable per customer on average?",
            "Do customers with higher product adoption have better retention (lower churn risk)?",
        ],
        "tricky": [
            "If we removed all SMB customers with ARR < $50k, how much revenue would we lose?",
            "Which region has the best health score improvement over the last 6 months? (Use signup date as proxy)",
            "Calculate customer lifetime value (use ARR × estimated years until churn based on risk level)",
        ]
    }
    
    return questions


if __name__ == "__main__":
    # Generate sample data
    df = generate_enterprise_customer_data(num_rows=500)
    print(df.head(10))
    print(f"\nDataset shape: {df.shape}")
    print(f"\nColumns: {df.columns.tolist()}")
    print(f"\nData types:\n{df.dtypes}")
