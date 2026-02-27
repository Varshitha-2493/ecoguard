from agents.swapper import find_swap
import json

agent_a = {"harmful_found": ["palm oil", "MSG", "artificial flavoring"]}
agent_b = {"eco_score": 38}
agent_c = {"verdict": "Avoid", "goal_conflicts": ["Palm Oil Free"]}
goals = ["Palm Oil Free", "Low Sodium"]

result = find_swap(agent_a, agent_b, agent_c, goals)
print(json.dumps(result, indent=2))