import random

class FaultConfig:
    def __init__(self):
        self.packet_loss = 0.1      # 10% loss
        self.delay_chance = 0.2     # 20% delay
        self.freeze_chance = 0.05   # 5% freeze

    def should_drop(self):
        return random.random() < self.packet_loss

    def should_delay(self):
        return random.random() < self.delay_chance

    def should_freeze(self):
        return random.random() < self.freeze_chance