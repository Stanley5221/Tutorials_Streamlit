import pandas as pd
import numpy as np

# UK regions with approximate populations (2010 baseline)
uk_regions = {
    'North East': {'code': 'NE', 'id': 1, 'pop_2010': 2596636},
    'North West': {'code': 'NW', 'id': 2, 'pop_2010': 7033000},
    'Yorkshire': {'code': 'YH', 'id': 3, 'pop_2010': 5316500},
    'East Midlands': {'code': 'EM', 'id': 4, 'pop_2010': 4567100},
    'West Midlands': {'code': 'WM', 'id': 5, 'pop_2010': 5433600},
    'East of England': {'code': 'EE', 'id': 6, 'pop_2010': 5846000},
    'London': {'code': 'LD', 'id': 7, 'pop_2010': 8174100},
    'South East': {'code': 'SE', 'id': 8, 'pop_2010': 8726300},
    'South West': {'code': 'SW', 'id': 9, 'pop_2010': 5288000},
    'Wales': {'code': 'WL', 'id': 10, 'pop_2010': 3065000},
    'Scotland': {'code': 'SC', 'id': 11, 'pop_2010': 5062000},
    'Northern Ireland': {'code': 'NI', 'id': 12, 'pop_2010': 1799000},
}

# Generate data for years 2010-2019
data = []
for year in range(2010, 2020):
    for region, info in uk_regions.items():
        # Simulate realistic growth rates (0.3-0.8% per year)
        growth_rate = 0.004 + np.random.normal(0, 0.0015)
        years_passed = year - 2010
        population = int(info['pop_2010'] * ((1 + growth_rate) ** years_passed))
        
        data.append({
            'states': region,
            'states_code': info['code'],
            'id': info['id'],
            'year': year,
            'population': population
        })

# Create DataFrame and save to CSV
df = pd.DataFrame(data)
df.to_csv('uk_population_reshaped.csv', index=True)
print("UK population dataset created successfully!")
print(df.head(15))
