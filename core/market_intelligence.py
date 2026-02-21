import random

class MarketIntelligence:

    def detect_regime(self):
        return random.choice(["TREND", "RANGE", "VOLATILE"])
