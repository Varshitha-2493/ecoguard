import requests
from groq import Groq
import os
import json
from dotenv import load_dotenv
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def find_swap(agent_a, agent_b, agent_c, health_goals):
    prompt = f"""You are a product recommendation expert for the Indian market.

Problems found with current product:
- Harmful ingredients: {agent_a.get('harmful_found', [])}
- Eco score: {agent_b.get('eco_score')}/100
- User's goal conflicts: {agent_c.get('goal_conflicts', [])}
- User's health goals: {health_goals}

Find a REAL, SPECIFIC alternative product available in India that fixes these problems.

Return ONLY a JSON object:
{{
  "swap_product": "specific real product name",
  "swap_brand": "brand name",
  "swap_reason": "why this is better in one sentence",
  "improvements": ["list 3-4 specific improvements over original"],
  "estimated_price": "Rs XXX-XXX",
  "eco_score_improvement": "+XX points (old to new)",
  "where_to_buy": "Amazon / BigBasket / both",
  "search_query": "amazon search query for this product"
}}

Only return the JSON."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )
    
    text = response.choices[0].message.content.strip()
    text = text.replace("```json", "").replace("```", "").strip()
    return json.loads(text)