from dataclasses import dataclass

@dataclass
class Destination:
    name: str
    country: str
    description: str
    base_cost: int
