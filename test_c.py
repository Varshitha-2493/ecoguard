from agents.health_guard import check_health
import json

agent_a = {"harmful_found": ["palm oil", "MSG", "artificial flavoring"], "processing_level": "Ultra-processed"}
agent_b = {"eco_score": 38}
goals = ["Palm Oil Free", "Low Sodium"]

result = check_health(agent_a, agent_b, goals)
print(json.dumps(result, indent=2))