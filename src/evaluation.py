def evaluate(results):
    return {
        "accept_rate": sum(results) / len(results) if results else 0,
        "latency_proxy": 1.0
    }
