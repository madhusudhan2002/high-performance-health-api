from src.services.processing_strategy import FastStrategy, ThoroughStrategy

class StrategyFactory:
    @staticmethod
    def get(mode: str):
        return FastStrategy() if mode == "fast" else ThoroughStrategy()