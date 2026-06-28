from src.data_generator import generate
from src.baseline import rule_policy

def run():
    df = generate(100)
    results = [rule_policy(r) for r in df.to_dict("records")]
    print("Baseline accepted:", sum(results))

if __name__ == "__main__":
    run()
