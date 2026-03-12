import json

def recommend_products(budget):

    with open("products.json") as f:
        products = json.load(f)

    filtered = []

    for p in products:
        if p["price"] <= budget:
            filtered.append(p)

    return filtered