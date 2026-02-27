from agents.eco_scorer import score_brand
import json

result = score_brand("Nestle", {"harmful_found": ["palm oil", "MSG", "artificial flavoring"]})
print(json.dumps(result, indent=2))