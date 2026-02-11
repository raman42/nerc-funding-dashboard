import pandas as pd
import random
from datetime import datetime, timedelta

# Set random seed for consistency
random.seed(42)

# Define data pools
institutions = [
    'University of Edinburgh', 'University of Oxford', 'University of Cambridge',
    'Imperial College London', 'University of Leeds', 'University of Bristol',
    'University of Manchester', 'Plymouth Marine Laboratory', 
    'British Antarctic Survey', 'National Oceanography Centre',
    'University of Southampton', 'University of Exeter', 'University of Glasgow',
    'University College London', 'Durham University'
]

research_areas = [
    'Climate Science', 'Marine Biology', 'Biodiversity & Conservation',
    'Atmospheric Science', 'Polar Science', 'Earth Science',
    'Environmental Chemistry', 'Hydrology', 'Oceanography'
]

regions = {
    'University of Edinburgh': 'Scotland',
    'University of Glasgow': 'Scotland',
    'Durham University': 'England',
    'University of Oxford': 'England',
    'University of Cambridge': 'England',
    'Imperial College London': 'England',
    'University of Leeds': 'England',
    'University of Bristol': 'England',
    'University of Manchester': 'England',
    'Plymouth Marine Laboratory': 'England',
    'British Antarctic Survey': 'England',
    'National Oceanography Centre': 'England',
    'University of Southampton': 'England',
    'University of Exeter': 'England',
    'University College London': 'England'
}

project_titles = [
    'Climate impacts on Arctic ecosystems',
    'Marine biodiversity monitoring in UK waters',
    'Carbon sequestration in peatland restoration',
    'Ocean acidification effects on coral reefs',
    'UK air quality monitoring network expansion',
    'Biodiversity loss in temperate forests',
    'Antarctic ice sheet dynamics and sea level',
    'Sustainable agriculture soil health',
    'Coastal erosion monitoring system',
    'Climate change adaptation strategies',
    'Deep ocean exploration and mapping',
    'Freshwater ecosystem resilience',
    'Urban green space biodiversity',
    'Renewable energy environmental impacts',
    'Microplastics in marine environments'
]

# Generate 120 grants
data = []
for i in range(1, 121):
    institution = random.choice(institutions)
    grant = {
        'grant_id': f'NE/T00{str(i).zfill(4)}/1',
        'title': random.choice(project_titles) + f' - Phase {random.randint(1,3)}',
        'amount': random.randint(180000, 650000),
        'start_year': random.choice([2020, 2021, 2022, 2023, 2024]),
        'institution': institution,
        'research_area': random.choice(research_areas),
        'region': regions[institution],
        'duration_months': random.choice([24, 30, 36, 42, 48])
    }
    data.append(grant)

# Create DataFrame
df = pd.DataFrame(data)

# Save to CSV
df.to_csv('nerc_grants_raw.csv', index=False)

print("✅ Data created successfully!")
print(f"Total grants: {len(df)}")
print(f"Total funding: £{df['amount'].sum():,}")
print(f"\nFirst few rows:")
print(df.head())