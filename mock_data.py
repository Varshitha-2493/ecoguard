MOCK_RESULTS = {
    "maggi noodles": {
        "product": "Maggi 2-Minute Noodles",
        "brand": "Nestle",
        "agent_a": {
            "harmful_found": ["Palm oil", "MSG", "Artificial flavoring", "Refined flour"],
            "processing_level": "Ultra-processed",
            "ingredient_count": 26,
            "summary": "Highly processed with multiple artificial additives and palm oil",
            "severity": "high"
        },
        "agent_b": {
            "eco_score": 28,
            "brand_rating": "Poor",
            "greenwashing_news": "Nestle accused of misleading recycling claims in 2024",
            "sustainability_summary": "Large carbon footprint, palm oil sourcing concerns"
        },
        "agent_c": {
            "personal_flags": ["Palm oil conflicts with your Palm Oil Free goal", "880mg sodium = 37% of daily limit"],
            "goal_conflicts": ["Palm Oil Free", "Low Sodium"],
            "hidden_concerns": ["MSG can cause sensitivity reactions", "Refined flour spikes blood sugar"],
            "nutrition_score": 22,
            "verdict": "Avoid",
            "personal_message": "This product conflicts with 2 of your health goals. Avoid for daily use."
        },
        "agent_d": {
            "swap_product": "Organic Tattva Brown Rice Noodles",
            "swap_brand": "Organic Tattva",
            "swap_reason": "No palm oil, 60% less sodium, certified organic, whole grain",
            "improvements": ["No palm oil", "60% less sodium", "Certified organic", "No MSG"],
            "estimated_price": "Rs 160-200",
            "eco_score_improvement": "+54 points (28 to 82)",
            "where_to_buy": "BigBasket / Amazon",
            "search_query": "organic tattva brown rice noodles"
        }
    },
    "britannia biscuits": {
        "product": "Britannia Good Day Butter Cookies",
        "brand": "Britannia",
        "agent_a": {
            "harmful_found": ["Palm oil", "Refined sugar", "Artificial flavoring", "Refined flour"],
            "processing_level": "Processed",
            "ingredient_count": 18,
            "summary": "Contains palm oil and high refined sugar with artificial additives",
            "severity": "medium"
        },
        "agent_b": {
            "eco_score": 45,
            "brand_rating": "Average",
            "greenwashing_news": "No major greenwashing scandals found",
            "sustainability_summary": "Palm oil sourcing partially certified, average packaging"
        },
        "agent_c": {
            "personal_flags": ["Palm oil conflicts with your Palm Oil Free goal", "High refined sugar 22g per serving"],
            "goal_conflicts": ["Palm Oil Free", "Low Sugar"],
            "hidden_concerns": ["Refined flour has no nutritional value", "Artificial flavoring source not disclosed"],
            "nutrition_score": 38,
            "verdict": "Limit",
            "personal_message": "Occasional treat is fine but not for daily use. Palm oil conflicts with your goal."
        },
        "agent_d": {
            "swap_product": "Early Foods Organic Ragi Almond Cookies",
            "swap_brand": "Early Foods",
            "swap_reason": "Whole grain ragi, no palm oil, naturally sweetened with jaggery",
            "improvements": ["No palm oil", "No refined sugar uses jaggery", "Whole grain ragi", "Certified organic"],
            "estimated_price": "Rs 180-220",
            "eco_score_improvement": "+34 points (45 to 79)",
            "where_to_buy": "BigBasket / Amazon / Flipkart",
            "search_query": "early foods organic ragi cookies"
        }
    },
    "amul butter": {
        "product": "Amul Butter Pasteurised",
        "brand": "Amul",
        "agent_a": {
            "harmful_found": ["High saturated fat", "High sodium"],
            "processing_level": "Minimally processed",
            "ingredient_count": 4,
            "summary": "Simple ingredients, mainly cream and salt. Minimal processing.",
            "severity": "low"
        },
        "agent_b": {
            "eco_score": 67,
            "brand_rating": "Good",
            "greenwashing_news": "No greenwashing concerns, cooperative model benefits farmers",
            "sustainability_summary": "Amul cooperative supports 3.6 million farmers directly"
        },
        "agent_c": {
            "personal_flags": ["High saturated fat 7g per serving", "Sodium 84mg per serving"],
            "goal_conflicts": ["Low Sodium"],
            "hidden_concerns": ["Dairy farming has high water usage", "Saturated fat adds up with daily use"],
            "nutrition_score": 61,
            "verdict": "Occasional",
            "personal_message": "Amul is one of the cleaner dairy options. Use in moderation."
        },
        "agent_d": {
            "swap_product": "Organic India Cultured Ghee A2",
            "swap_brand": "Organic India",
            "swap_reason": "A2 milk sourced, organic certified, easier to digest than regular butter",
            "improvements": ["A2 milk easier digestion", "Certified organic", "No added salt", "Higher smoke point"],
            "estimated_price": "Rs 450-550",
            "eco_score_improvement": "+15 points (67 to 82)",
            "where_to_buy": "BigBasket / Amazon",
            "search_query": "organic india a2 cultured ghee"
        }
    }
}