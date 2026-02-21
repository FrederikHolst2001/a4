import random

class StrategyPopulation:

    def __init__(self, config):
        self.symbols = config["symbols"]
        self.population_size = config["population_size"]
        self.strategies = [self._random_strategy() for _ in range(self.population_size)]

    def _random_strategy(self):
        return {
            "bias": random.random(),
            "preferred_regime": random.choice(["TREND","RANGE","VOLATILE"]),
            "score": 0
        }

    def update_scores(self, positions, regime):
        for s in self.strategies:
            if s["preferred_regime"] == regime:
                s["score"] += random.uniform(0, 1)
            else:
                s["score"] += random.uniform(-1, 0)

    def retire_weak(self, threshold):
        self.strategies = [s for s in self.strategies if s["score"] > threshold]

    def add_strategy(self, strategy):
        self.strategies.append(strategy)

    def generate_trade(self, lot, regime):

        candidates = [s for s in self.strategies if s["preferred_regime"] == regime]

        if not candidates:
            return None

        best = max(candidates, key=lambda x: x["score"])

        action = "BUY" if random.random() < best["bias"] else "SELL"

        return {
            "symbol": random.choice(self.symbols),
            "action": action,
            "lot": lot
        }
