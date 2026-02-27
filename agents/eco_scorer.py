from groq import Groq
import os
import json
from dotenv import load_dotenv
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def score_brand(brand, agent_a_data):
    prompt = f"""You are a sustainability analyst. Evaluate the brand "{brand}".

Known harmful ingredients in their product: {agent_a_data.get('harmful_found', [])}

Return ONLY a JSON object:
{{
  "eco_score": <number 0-100>,
  "brand_rating": "Poor OR Average OR Good OR Excellent",
  "greenwashing_news": "any known greenwashing controversy or 'No major concerns found'",
  "sustainability_summary": "2 sentence summary of brand's real environmental record"
}}

Base this on real documented information about {brand}. Only return the JSON."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=400
    )
    
    text = response.choices[0].message.content.strip()
    text = text.replace("```json", "").replace("```", "").strip()
    return json.loads(text)