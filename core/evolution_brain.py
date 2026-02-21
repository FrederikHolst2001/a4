import random

class EvolutionBrain:

    def __init__(self, config, population):
        self.population = population
        self.mutation_rate = config["mutation_rate"]
        self.retirement_threshold = config["retirement_threshold"]

    def mutate(self, strategy):
        new_strategy = strategy.copy()
        new_strategy["bias"] += random.uniform(-0.1, 0.1)
        new_strategy["bias"] = max(0, min(1, new_strategy["bias"]))
        new_strategy["score"] = 0
        return new_strategy

    def evolve(self):

        self.population.retire_weak(self.retirement_threshold)

        survivors = list(self.population.strategies)

        for s in survivors:
            if random.random() < self.mutation_rate:
                self.population.add_strategy(self.mutate(s))
