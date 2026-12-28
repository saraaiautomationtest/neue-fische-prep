# 1. Define a list of 4-5 customer dictionaries
leads = [
    {"name": "Lukas Weber", "country": "Germany", "budget": 2500},
    {"name": "Zaphod Beeblebrox", "country": "", "budget": 4200},
    {"name": "Sofia Rossi", "country": "Italy", "budget": 750},
    {"name": "Liam Smith", "country": "UK", "budget": 1500},
]
print("--- High-Value Leads (Budget >= 1000 EUR) ---")

# high_value_leads = [lead for lead in leads if lead["budget"]>=1000]
# print(high_value_leads)

for lead in leads:
    #Handle blank country safely
    country = lead["country"] if lead["country"] else "unknown"
    # Filter for budget >= 1000 and print cleanly
    if lead["budget"] >=1000:
        print(f"Lead: {lead["name"]}  Country: {lead["country"]} Budget: €{lead["budget"]}")