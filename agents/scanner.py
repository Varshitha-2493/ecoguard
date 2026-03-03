import requests
from groq import Groq
import os
import json
from dotenv import load_dotenv
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def scan_product(product_name):
    # Step 1: Try Open Food Facts
    try:
        url = f"https://world.openfoodfacts.org/cgi/search.pl"
        params = {
            "search_terms": product_name,
            "search_simple": 1,
            "action": "process",
            "json": 1,
            "page_size": 1,
            "lc": "en"
        }
        response = requests.get(url, params=params, timeout=8)
        data = response.json()

        if data.get("products") and len(data["products"]) > 0:
            product = data["products"][0]
            ingredients_text = product.get("ingredients_text", "")
            brand = product.get("brands", "Unknown")
            product_name_found = product.get("product_name", product_name)
            if ingredients_text:
                nutriments = product.get("nutriments", {})
                return analyze_ingredients(product_name_found, brand, ingredients_text, nutriments)
    except Exception:
        # any error hitting Open Food Facts should not crash the flow; we'll fallback below
        pass

    # Step 2: Fallback to Groq AI knowledge
    return groq_ingredient_fallback(product_name)


def analyze_ingredients(product_name, brand, ingredients_text, nutriments={}):
    # Extract nutrition from Open Food Facts data
    protein = nutriments.get("proteins_100g", "N/A")
    carbs = nutriments.get("carbohydrates_100g", "N/A")
    fat = nutriments.get("fat_100g", "N/A")
    calories = nutriments.get("energy-kcal_100g", "N/A")
    sodium = nutriments.get("sodium_100g", "N/A")
    sugar = nutriments.get("sugars_100g", "N/A")
    fiber = nutriments.get("fiber_100g", "N/A")

    prompt = f"""Analyze these ingredients for "{product_name}" by {brand}.

Ingredients: {ingredients_text}

Known nutrition per 100g:
- Protein: {protein}g
- Carbohydrates: {carbs}g
- Fat: {fat}g
- Calories: {calories} kcal
- Sodium: {sodium}g
- Sugar: {sugar}g
- Fiber: {fiber}g

Return ONLY a JSON object:
{{
  "product": "{product_name}",
  "brand": "{brand}",
  "harmful_found": ["list harmful ingredients found"],
  "processing_level": "Ultra-processed OR Processed OR Minimally processed",
  "ingredient_count": <number>,
  "summary": "one sentence summary",
  "severity": "high OR medium OR low",
  "nutrition": {{
    "protein_g": {protein},
    "carbs_g": {carbs},
    "fat_g": {fat},
    "calories_kcal": {calories},
    "sodium_g": {sodium},
    "sugar_g": {sugar},
    "fiber_g": {fiber},
    "per": "100g"
  }}
}}

Only return the JSON, nothing else."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=600
    )

    text = response.choices[0].message.content.strip()
    text = text.replace("```json", "").replace("```", "").strip()
    return json.loads(text)

def groq_ingredient_fallback(product_name):
    prompt = f"""You know common Indian food products well.
For "{product_name}", provide ingredient and nutrition analysis.

Return ONLY a JSON object:
{{
  "product": "{product_name}",
  "brand": "best guess brand name",
  "harmful_found": ["list harmful ingredients"],
  "processing_level": "Ultra-processed OR Processed OR Minimally processed",
  "ingredient_count": <estimated number>,
  "summary": "one sentence summary",
  "severity": "high OR medium OR low",
  "nutrition": {{
    "protein_g": <number or "N/A">,
    "carbs_g": <number or "N/A">,
    "fat_g": <number or "N/A">,
    "calories_kcal": <number or "N/A">,
    "sodium_g": <number or "N/A">,
    "sugar_g": <number or "N/A">,
    "fiber_g": <number or "N/A">,
    "per": "100g"
  }}
}}

Only return the JSON, nothing else."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=600
    )

    text = response.choices[0].message.content.strip()
    text = text.replace("```json", "").replace("```", "").strip()
    return json.loads(text)