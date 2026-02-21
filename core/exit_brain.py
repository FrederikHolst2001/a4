import random

class ExitBrain:

    def __init__(self, config):
        self.tp = config["take_profit_usd"]
        self.sl = config["stop_loss_usd"]

    def evaluate_exit(self, position, regime):

        if position.profit >= self.tp:
            print("TP reached")
            return "CLOSE"

        if position.profit <= self.sl:
            print("SL reached")
            return "CLOSE"

        if regime == "VOLATILE" and random.random() < 0.3:
            print("Volatile regime exit")
            return "CLOSE"

        return "HOLD"
