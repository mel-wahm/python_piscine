from ex3.FantasyCardFactory import FantasyCardFactory
from ex3.AggressiveStrategy import AggressiveStrategy
from ex3.GameEngine import GameEngine

print("=== DataDeck Game Engine ===")
print()

factory = FantasyCardFactory()
strategy = AggressiveStrategy()
engine = GameEngine()

print("Configuring Fantasy Card Game...")
engine.configure_engine(factory, strategy)
print()

engine.simulate_turn()
print()

print("Game Report:")
print(engine.get_engine_status())
print()
print("Abstract Factory + Strategy Pattern: Maximum flexibility achieved!")
