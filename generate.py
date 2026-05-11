import csv
import random
from datetime import datetime, timedelta

random.seed(42)

crimes = ["Theft", "THEFT", "theft", "Robbery", "ROBBERY", "Assault", 
          "assault", "Burglary", "burglary", "Fraud", "FRAUD", None]
locations = ["Street", "Residence", "RESIDENCE", "Apartment", 
             "apartment", "School", "SCHOOL", None, ""]
districts = [1,2,3,4,5,6,7,8,9,10,None,"N/A","unknown"]
arrested = ["true","false","True","False","TRUE","FALSE","1","0",None]

rows = []
base_date = datetime(2020, 1, 1)

for i in range(1000):
    date = base_date + timedelta(days=random.randint(0,1000))
    date_str = date.strftime("%m/%d/%Y %H:%M:%S") if random.random() > 0.05 else date.strftime("%Y-%m-%d")
    
    rows.append({
        "ID": i if random.random() > 0.02 else None,
        "Date": date_str,
        "Crime_Type": random.choice(crimes),
        "Location": random.choice(locations),
        "District": random.choice(districts),
        "Arrested": random.choice(arrested),
        "Latitude": round(random.uniform(41.6, 42.0), 6) if random.random() > 0.1 else None,
        "Longitude": round(random.uniform(-87.9, -87.5), 6) if random.random() > 0.1 else None,
        "Duplicate_Flag": random.choice([0,0,0,0,1])
    })

# Add duplicates
for _ in range(50):
    rows.append(random.choice(rows))

random.shuffle(rows)

with open("crimes_messy.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(f"Generated {len(rows)} rows with intentional mess")
