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
                return analyze_ingredients(product_name_found, brand, ingredients_text)
    except Exception as e:
        print(f"Open Food Facts failed: {e}")
    
    # Step 2: Fallback to Groq AI knowledge
    return groq_ingredient_fallback(product_name)


def analyze_ingredients(product_name, brand, ingredients_text):
    prompt = f"""Analyze these ingredients for the product "{product_name}" by {brand}.

Ingredients: {ingredients_text}

Return ONLY a JSON object with these exact fields:
{{
  "product": "{product_name}",
  "brand": "{brand}",
  "harmful_found": ["list of harmful ingredients found like palm oil, MSG, trans fat, artificial colors, HFCS, sodium benzoate"],
  "processing_level": "Ultra-processed OR Processed OR Minimally processed",
  "ingredient_count": <number>,
  "summary": "one sentence summary",
  "severity": "high OR medium OR low"
}}

Only return the JSON, nothing else."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )
    
    text = response.choices[0].message.content.strip()
    text = text.replace("```json", "").replace("```", "").strip()
    return json.loads(text)


def groq_ingredient_fallback(product_name):
    prompt = f"""You know the ingredients of common Indian food products.
For "{product_name}", provide ingredient analysis.

Return ONLY a JSON object:
{{
  "product": "{product_name}",
  "brand": "best guess brand name",
  "harmful_found": ["list any harmful ingredients this product typically contains"],
  "processing_level": "Ultra-processed OR Processed OR Minimally processed",
  "ingredient_count": <estimated number>,
  "summary": "one sentence summary",
  "severity": "high OR medium OR low"
}}

Only return the JSON, nothing else."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=500
    )
    
    text = response.choices[0].message.content.strip()
    text = text.replace("```json", "").replace("```", "").strip()
    return json.loads(text)