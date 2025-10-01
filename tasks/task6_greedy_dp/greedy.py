
def greedy_algorithm(items: dict, budget: int) -> list[str]:
    ranked = sorted(items.items(), key=lambda kv: kv[1]['calories']/kv[1]['cost'], reverse=True)
    picked, total = [], 0
    for name, meta in ranked:
        if total + meta['cost'] <= budget:
            picked.append(name)
            total += meta['cost']
    return picked
