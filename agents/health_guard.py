import requests
from groq import Groq
import os
import json
from dotenv import load_dotenv
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def check_health(agent_a, agent_b, health_goals):
    prompt = f"""You are a personal health advisor.

Product analysis:
- Harmful ingredients: {agent_a.get('harmful_found', [])}
- Processing level: {agent_a.get('processing_level')}
- Eco score: {agent_b.get('eco_score')}

This specific user's health goals: {health_goals}

Return ONLY a JSON object:
{{
  "personal_flags": ["list flags that specifically conflict with the user's stated goals above"],
  "goal_conflicts": ["which of their goals are violated"],
  "hidden_concerns": ["2-3 concerns the user may not know about"],
  "nutrition_score": <number 0-100>,
  "verdict": "Avoid OR Limit OR Occasional OR Safe",
  "personal_message": "one sentence personalised to their specific goals"
}}

Be specific — say 'conflicts with YOUR [goal name] goal', not generic advice. Only return JSON."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )
    
    text = response.choices[0].message.content.strip()
    text = text.replace("```json", "").replace("```", "").strip()
    return json.loads(text)