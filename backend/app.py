import pandas as pd
import numpy as np
import re
import os


RAW_DATA_PATH = os.path.join('data', 'raw', 'job_descriptions.csv')

PROCESSED_DATA_PATH = os.path.join(
    'data', 'processed', 'request_1_ux_companies.csv')

try:

    os.makedirs(os.path.dirname(PROCESSED_DATA_PATH), exist_ok=True)

    df = pd.read_csv(RAW_DATA_PATH)

    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

    df['min_experience'] = df['experience'].str.extract(r'(\d+)').astype(float)

    def parse_avg_salary(salary_str):
        if not isinstance(salary_str, str):
            return np.nan

        salary_str = salary_str.replace('$', '').replace(',', '').strip()
        parts = salary_str.split('-')
        nums = []
        for part in parts:
            try:
                part = part.strip()
                num = float(part.upper().replace('K', '')) * \
                    1000 if 'K' in part.upper() else float(part)
                nums.append(num)
            except ValueError:
                continue
        return np.mean(nums) if nums else np.nan

    df['avg_salary'] = df['salary_range'].apply(parse_avg_salary)

  # Filter for UX/UI Designer roles with specific conditions
    df1 = df.copy()
    ux_mask = df1['job_title'].str.contains(
        'UX/UI Designer', case=False, na=False)
    df1 = df1[ux_mask]
    df1 = df1[(df1['company'].str.len() > 5) &
              (df1['job_title'].str.len() > 5)]

    if not df1.empty:
        df1.to_csv(PROCESSED_DATA_PATH, index=False)
        print(f"Success: Clean data saved to {PROCESSED_DATA_PATH}")

except FileNotFoundError:
    print(
        f"CRITICAL ERROR: The dataset file was not found at {RAW_DATA_PATH}.")
    print("Please make sure the 1.62GB 'job_descriptions.csv' file is placed in the 'backend/data/raw/' directory.")
except KeyError as e:
    print(f"CRITICAL ERROR: A required column was not found in the data: {e}")
