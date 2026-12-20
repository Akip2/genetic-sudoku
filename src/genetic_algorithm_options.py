from dataclasses import dataclass

@dataclass
class GeneticAlgorithmOptions:
    initial_population_size: int = 100
    max_population_size: int = 10
    tournament_size: int = 5