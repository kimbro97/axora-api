from dataclasses import dataclass


@dataclass
class CreateCompanyCommand:
    name: str
    slug: str
