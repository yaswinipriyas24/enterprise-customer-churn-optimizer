import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_enterprise_data():
    print("🚀 Starting synthetic transaction generation pipeline...")
    
    # 1. Establish Statistical Seed Consistency
    np.random.seed(42)
    
    # 2. Build OS-Agnostic Directory Structure
    raw_data_dir = os.path.join("data", "raw")
    os.makedirs(raw_data_dir, exist_ok=True)
    output_filepath = os.path.join(raw_data_dir, "sales_data.csv")

    # 3. Model Customer Cohorts & Signup Timelines
    customer_ids = [f"CUST-{i:04d}" for i in range(1, 301)]
    base_date = datetime(2025, 5, 1)
    customer_signups = {
        cid: base_date + timedelta(days=int(np.random.randint(0, 300)))
        for cid in customer_ids
    }

    # 4. Generate the Transaction Log Stream
    raw_records = []
    for i in range(5000):
        cust = np.random.choice(customer_ids)
        signup_date = customer_signups[cust]
        
        # Add random time gaps since they joined
        days_elapsed = np.random.randint(0, 365)
        tx_date = signup_date + timedelta(days=days_elapsed)
        
        # Lock historical boundaries to our "today" snapshot (May 2026)
        if tx_date > datetime(2026, 5, 1):
            continue
            
        # Distribute transaction values using an exponential mathematical scale
        amount = round(float(np.random.exponential(scale=160) + 15), 2)
        
        # Inject an intentional 5% anomaly rate for order returns/refunds
        if np.random.rand() < 0.05:
            amount = -abs(amount)
            
        raw_records.append([f"TX-{i+10000:05d}", cust, tx_date, amount])

    # 5. Build Structured DataFrame & Export
    df = pd.DataFrame(raw_records, columns=["TransactionID", "CustomerID", "TransactionDate", "Amount"])
    df.to_csv(output_filepath, index=False)
    print(f"✅ Success! 5,000 transaction log rows compiled and saved to: {output_filepath}")

if __name__ == "__main__":
    generate_enterprise_data()