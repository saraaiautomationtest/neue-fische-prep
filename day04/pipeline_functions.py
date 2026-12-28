def clean_lead(lead):
    lead["country"]=  lead["country"] if lead["country"] else "Unknown"
    lead["tier"]="Enterprise" if lead["budget"] >= 2000 else "Standard"
    return lead

leads = [
    {"name": "Lukas Weber", "country": "Germany", "budget": 2500},
    {"name": "Zaphod Beeblebrox", "country": "", "budget": 4200},
    {"name": "Sofia Rossi", "country": "Italy", "budget": 750},
    {"name": "Liam Smith", "country": "UK", "budget": 1500},
]
cleaned_leads = []
# for lead in leads:   
#     cleaned_leads.append(clean_lead(lead))
cleaned_leads = [clean_lead(lead) for lead in leads]

##print(cleaned_leads)
results = []
def filter_by_tier(leads, target_tier="Enterprise"):
    # for lead in leads:
    #     if lead["tier"] == target_tier:
    #         results.append(lead)
    results = [lead for lead in leads if lead["tier"] == target_tier]
    return results
filtered_cleaned_leads = filter_by_tier(leads, "Standard")
print("Filtered Enterprise Leads:",filtered_cleaned_leads)