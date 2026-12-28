import json
class Lead:
    def __init__(self,name, country, budget):
        self.name = name
        self.country = country if country else "Unknown" #clean country automatically the moment a Lead is created inside __init__
        self.budget = budget

    def summary(self):
        return f"{self.name} ({self.country}) - €{self.budget}"

    def to_dict(self):
        return {
            "name": self.name,
            "country": self.country,
            "budget": self.budget
        }
# leads = []
# lead1 = Lead("Elena Rostova", "Germany", 3500)
# lead2 = Lead("Zaphod Beeblebrox", "",  4200)
# lead3 = Lead("Sofia Rossi", "Italy",  750)
# leads.append(lead1)
# leads.append(lead2)
# leads.append(lead3)

leads = [
    Lead("Elena Rostova", "Germany", 3500),
    Lead("Zaphod Beeblebrox", "", 4200),
    Lead("Sofia Rossi", "Italy", 750),
]
print(leads) #[<__main__.Lead object at 0x7050c4172660>, <__main__.Lead object at 0x7050c4158e10>, <__main__.Lead object at 0x7050c4158f50>]

leads_dict = [lead.to_dict() for lead in leads]
print(leads_dict) #[{'name': 'Elena Rostova', 'country': 'Germany', 'budget': 3500}, {'name': 'Zaphod Beeblebrox', 'country': 'Unknown', 'budget': 4200}, {'name': 'Sofia Rossi', 'country': 'Italy', 'budget': 750}]

summary = [lead.summary() for lead in leads]

with open("leads_output.json","w", encoding="utf-8") as file:
    json.dump(leads_dict , file, indent=2)

print(summary) #['Elena Rostova (Germany) - €3500', 'Zaphod Beeblebrox (Unknown) - €4200', 'Sofia Rossi (Italy) - €750']
