import time
from .mt5_connector import MT5Connector
from .strategy_population import StrategyPopulation
from .evolution_brain import EvolutionBrain
from .exit_brain import ExitBrain
from .market_intelligence import MarketIntelligence

class UnifiedIntelligenceEngine:

    def __init__(self, config):
        self.config = config
        self.mt5 = MT5Connector()

        self.population = StrategyPopulation(config)
        self.evolution = EvolutionBrain(config, self.population)
        self.market_ai = MarketIntelligence()
        self.exit_brain = ExitBrain(config)

    def run(self):
        print("V10 Unified Intelligence Started")

        while True:

            regime = self.market_ai.detect_regime()
            print("Market regime:", regime)

            positions = self.mt5.open_positions()

            # EXIT CONTROL
            for p in positions:
                decision = self.exit_brain.evaluate_exit(p, regime)
                if decision == "CLOSE":
                    self.mt5.close_position(p)

            # EVOLUTION UPDATE
            self.population.update_scores(positions, regime)
            self.evolution.evolve()

            # STRATEGY SELECTION
            trade = self.population.generate_trade(
                self.config["base_lot"], regime
            )

            if trade:
                self.mt5.execute(trade)

            time.sleep(10)
