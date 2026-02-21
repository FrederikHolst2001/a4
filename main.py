from core.engine import UnifiedIntelligenceEngine
from core.config import load_config

if __name__ == "__main__":
    config = load_config()
    engine = UnifiedIntelligenceEngine(config)
    engine.run()
