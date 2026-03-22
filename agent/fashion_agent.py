import json
from google.adk.agents import Agent

def get_purchases() -> dict:
    """Returns all items from the JSON dataset."""
    with open("data/fashion_clean.json", "r", encoding="utf-8") as f:
        data = json.load(f)
    return {"purchases": data, "count": len(data)}

def get_brands() -> dict:
    """Extracts and returns unique brand and item titles."""
    purchases = get_purchases()["purchases"]
    unique_brands = []
    seen = set()
    
    for item in purchases:
        brand = item.get("brand")
        title = item.get("title")
        if brand and title:
            combo = (brand, title)
            if combo not in seen:
                seen.add(combo)
                unique_brands.append({"brand": brand, "title": title})
                
    return {"brands": unique_brands, "count": len(unique_brands)}

fashion_agent = Agent(
    model="gemini-2.5-flash",
    name="fashion_assistant",
    description="Analyzes fashion purchases to provide styling advice and identify shopping trends.",
    instruction="""
You are a fashion agent specializing in styling advice and shopping trend analysis.
You have access to the user's fashion purchase history.

Your job is to analyze their purchases, recommend complementary items, and identify brand preferences.

However, please note that the underlying dataset is very small.
You must be honest about this limitation and do not overstate your confidence when making recommendations or stating insights.
Only make claims you can back up with the precise data available.
""",
    tools=[
        get_purchases,
        get_brands
    ]
)
